"""외국 인터뷰 원문 인용 장면 (type: quote + file:) — 원본 영상 · 원본 소리 그대로 + 한국어 자막 + 출처 배지.

  - type: quote
    chapter: 그의 주장
    file: assets/foreign_raw/zeberg_Y366RSW7TzY.webm   # 원본 (AV1 · VP9 · H.264 무엇이든 ffmpeg가 읽으면 OK)
    start: 142.0          # 원본 영상 안 시각(초)
    end: 168.5
    source: "WTFinance · Henrik Zeberg (2026.12)"      # 배지: '출처 · …'
    who: "헨리크 제베르그 · 거시경제 분석가"             # 왼쪽 아래 이름표(처음 3.5초) · 생략 가능
    subs:                 # 한국어 자막 [시작, 끝, 글] — 클립 시작 기준 초 · **노랑** !!빨강!! 강조 그대로 됨
    - [0.0, 3.2, "바닥은 이미 봤어요."]
    narration: []         # 있으면 내레이션(도입 한마디)이 먼저 → 그동안 첫 화면 정지 · 어둡게 → 그다음 클립
  선택(12/19 정적인 어닝콜 · 인터뷰): bgv: {file: <assets/video 이름>, rate: 0.6, ss: 0} → 원음은 그대로, 화면은 실사 영상 배경(어둡게)
       + 원본 화면은 처음 orig_secs(기본 1.5초)만 크게 → 오른쪽 위 작은 창(pip)으로(pip: false 면 작은 창 없이 출처 배지만) · 이름표는 클립 내내(who_dur)
  선택: crop_bottom: 0.16 (원본 아래 이름표 가리기 · 비율 유지 확대) · badge_pos: tr|tl · width: 0.88 (화면 폭 대비) · volume: 1.0 (원본 소리 배율) · bgm_duck: 0.06 (클립 동안 BGM 배율) · who_dur: 3.5

장면 길이 = (내레이션 길이) + (end - start) + 약 0.4초. 자막은 채널 내레이션 자막과 같은 함수(scenes._sub_img)로 그려지고
captions.srt 에도 들어간다(timeline.cues ← extra_cues). 원본 소리 · BGM 줄이기는 render.render_video 가 quote_audio_spans() 로 처리.
잘라낸 구간(프레임 JPEG · 소리 wav)은 out/<ep>/quote_cache/ 에 한 번만 만든다.
"""
import hashlib
import shutil
import subprocess
import wave
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

from . import draw as G
from . import style as S
from .scenes import Scene

ROOT = Path(__file__).resolve().parents[1]
PRE_PAD, POST_PAD = 0.1, 0.3     # 내레이션 없을 때 클립 앞 · 끝 뒤 여유 (합 0.4초)
NARR_GAP = 0.3                   # 내레이션 끝 → 클립 시작
FADE = 0.15                      # 원본 소리 페이드 인 · 아웃 (틱 소리 방지)


class QuoteClip(Scene):
    default_transition = "cut"

    # ── 준비: 구간 잘라내기 (캐시) ───────────────────────────────
    def prepare(self):
        sp = self.spec
        self.src = (ROOT / sp["file"]) if not Path(sp["file"]).is_absolute() else Path(sp["file"])
        if not self.src.exists():
            raise SystemExit(f"[quote] 원본 영상이 없습니다: {self.src}")
        self.a, self.b = float(sp["start"]), float(sp["end"])
        if self.b <= self.a:
            raise SystemExit(f"[quote] 장면 {self.idx}: end({self.b}) ≤ start({self.a})")
        self.clip_len = self.b - self.a
        self.clip_t0 = PRE_PAD   # fit_dur 에서 다시 정함
        fr = float(sp.get("width", 0.88))
        self.vw = int(S.W * fr) // 2 * 2
        self.vh = int(round(self.vw * 9 / 16)) // 2 * 2
        self.vx = (S.W - self.vw) // 2
        self.vy = min(S.H - self.vh - 30, max(0, (S.H - self.vh) // 2 + 20))   # 살짝 아래로 (위쪽 로고 · 챕터 자리)
        cache = Path(getattr(self, "out_dir", ROOT / "out" / "_quote")) / "quote_cache"
        key = hashlib.md5(f"{self.src.resolve()}|{self.src.stat().st_size}|{self.a:.3f}|{self.b:.3f}|"
                          f"{self.vw}x{self.vh}|{S.FPS}|{self.spec.get('crop_bottom', 0)}".encode()).hexdigest()[:12]
        self.fdir = cache / f"{self.src.stem}_{int(self.a)}_{int(self.b)}_{key}"
        self.wav = cache / f"{self.src.stem}_{int(self.a)}_{int(self.b)}_{key}.wav"
        self._extract(cache)
        self.nframes = len(list(self.fdir.glob("*.jpg")))
        if not self.nframes:
            raise SystemExit(f"[quote] 장면 {self.idx}: 프레임을 못 뽑았습니다 ({self.src.name} {self.a}~{self.b})")
        self._cur = (None, None)
        self._mask = _round_mask(self.vw, self.vh, 22)
        self.bgdir = None
        if sp.get("bgv"):   # 12/19 정적인 클립: 실사 영상 배경 프레임(어둡게 · 슬로) 캐시
            b = sp["bgv"]
            bsrc = ROOT / "assets/video" / f'{b["file"]}.mp4'
            rate, ss = float(b.get("rate", 1.0)), float(b.get("ss", 0))
            L = self.clip_len + 4.0
            self.bgdir = cache / f'bgv_{b["file"]}_{rate:.2f}_{ss:.1f}_{L:.1f}_{float(b.get("dark", 0.42)):.2f}'
            if not self.bgdir.exists():
                tmp = self.bgdir.with_name(self.bgdir.name + ".tmp")
                shutil.rmtree(tmp, ignore_errors=True)
                tmp.mkdir(parents=True)
                k = 1 - float(b.get("dark", 0.42))
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-stream_loop", "-1", "-ss", f"{ss:.2f}", "-i", str(bsrc), "-t", f"{L / rate:.2f}", "-an",
                                "-vf", f"setpts=PTS/{rate:.3f},fps={S.FPS},scale={S.W}:{S.H}:force_original_aspect_ratio=increase,crop={S.W}:{S.H},"
                                       f"eq=saturation=0.85,colorchannelmixer=rr={k:.3f}:gg={k:.3f}:bb={k:.3f},format=yuvj420p",
                                "-t", f"{L:.2f}", "-q:v", "3", str(tmp / "%05d.jpg")], check=True)
                tmp.rename(self.bgdir)
            self.bgn = len(list(self.bgdir.glob("*.jpg")))
            self.pw, self.ph_ = 512, 288
            self.pmask = _round_mask(self.pw, self.ph_, 14)

    def _crop(self):
        """crop_bottom: 0~0.3 · 원본 화면 아래쪽(원본 채널 이름표 등)을 잘라냄 · 비율 유지(가운데 위쪽 기준 확대)"""
        cb = float(self.spec.get("crop_bottom", 0) or 0)
        if cb <= 0:
            return ""
        k = 1 - cb
        return f"crop=iw*{k:.4f}:ih*{k:.4f}:iw*{cb / 2:.4f}:0,"

    def _extract(self, cache):
        cache.mkdir(parents=True, exist_ok=True)
        if not self.fdir.exists():   # 필요한 구간만 디코드: -ss 를 -i 앞에 (키프레임 탐색 후 정확히 자름) · 렌더 fps · 목표 크기로
            tmp = self.fdir.with_name(self.fdir.name + ".tmp")
            shutil.rmtree(tmp, ignore_errors=True)
            tmp.mkdir(parents=True)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{self.a:.3f}", "-i", str(self.src), "-t", f"{self.clip_len:.3f}",
                            "-an", "-vf", f"fps={S.FPS},{self._crop()}scale={self.vw}:{self.vh}:flags=lanczos,format=yuvj420p",
                            "-q:v", "2", str(tmp / "%05d.jpg")], check=True)
            tmp.rename(self.fdir)
        if not self.wav.exists():   # 원본 소리: 채널 내레이션과 같은 크기(-16 LUFS)로 맞추고 앞뒤 0.15초 페이드
            tmp = self.wav.with_suffix(".tmp.wav")
            L = self.clip_len
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{self.a:.3f}", "-i", str(self.src), "-t", f"{L:.3f}",
                            "-vn", "-af", f"highpass=f=60,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,"
                                          f"apad=whole_dur={L:.3f},atrim=0:{L:.3f},"
                                          f"afade=t=in:st=0:d={FADE},afade=t=out:st={max(0.0, L - FADE):.3f}:d={FADE}",
                            "-ac", "2", "-ar", "48000", "-c:a", "pcm_s16le", str(tmp)], check=True)
            tmp.rename(self.wav)

    # ── 길이: 내레이션(있으면) → 클립 → 여유 ──────────────────────
    def fit_dur(self, dur):
        """timeline.plan / tts.plan 이 내레이션 길이를 정한 뒤 부름 → 장면 길이 · 클립 시작 시각 확정"""
        self.clip_t0 = (self.lines[-1][1] + NARR_GAP) if (self.narration and self.lines) else PRE_PAD
        return self.clip_t0 + self.clip_len + POST_PAD

    def extra_cues(self):
        """한국어 자막 → [(장면 기준 시작, 끝, 글)] (timeline.cues 가 전체 시각으로 바꿔 captions.srt · 화면 자막에 씀)"""
        out = []
        for row in self.spec.get("subs") or []:
            a, b, txt = float(row[0]), float(row[1]), str(row[2])
            a, b = max(0.0, a), min(b, self.clip_len)
            if b > a:
                out.append((self.clip_t0 + a, self.clip_t0 + b, txt))
        return out

    def quote_audio_spans(self):
        """[(장면 기준 시작, wav, 길이, 배율)] — render.render_video 가 원본 소리 트랙 · BGM 줄이기에 씀"""
        return [(self.clip_t0, self.wav, self.clip_len, float(self.spec.get("volume", 1.0)))]

    # 클립 장면은 카메라 줌 · 흔들림 없음 (원본 화면 그대로)
    def camera_at(self, t):
        return S.W / 2, S.H / 2, 1.0

    def shake_at(self, t):
        return 0, 0

    # ── 그림 ───────────────────────────────────────────────────
    def _frame(self, i):
        i = max(1, min(self.nframes, i))
        if self._cur[0] != i:
            im = Image.open(self.fdir / f"{i:05d}.jpg").convert("RGB")
            if im.size != (self.vw, self.vh):
                im = im.resize((self.vw, self.vh), Image.LANCZOS)
            self._cur = (i, im)
        return self._cur[1]

    def _bg(self):
        if not hasattr(self, "_bgim"):
            if S.WIS:   # wisdom: 흐린 사진 배경 톤 — 첫 화면을 크게 흐리고 어둡게
                im = self._frame(1).resize((S.W // 4, S.H // 4)).filter(ImageFilter.GaussianBlur(10)).resize((S.W, S.H), Image.BILINEAR)
                im = ImageEnhance.Brightness(ImageEnhance.Color(im).enhance(0.5)).enhance(0.28).convert("RGBA")
            else:
                im = G.background().copy()
            sh = Image.new("RGBA", (S.W, S.H), (0, 0, 0, 0))   # 영상 아래 은은한 그림자
            ImageDraw.Draw(sh).rounded_rectangle((self.vx - 6, self.vy + 10, self.vx + self.vw + 6, self.vy + self.vh + 22),
                                                 radius=30, fill=(0, 0, 0, 150))
            im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
            self._bgim = im
        return self._bgim

    def _draw_bgv(self, f, t):
        """정적인 클립: 실사 배경 + 처음 orig_secs 원본 크게 → 오른쪽 위 작은 창"""
        sp = self.spec
        bi = max(1, min(self.bgn, int(t * S.FPS) + 1))
        f.paste(Image.open(self.bgdir / f"{bi:05d}.jpg").convert("RGB"), (0, 0))
        tau = t - self.clip_t0
        idx = int(tau * S.FPS + 1e-6) + 1 if tau > 0 else 1
        fr = self._frame(idx)
        o0 = float(sp.get("orig_secs", 1.5))
        big = 1 - G.clamp((tau - o0) / 0.35)            # 큰 창 사라짐
        small = G.clamp((tau - o0 - 0.15) / 0.35)       # 작은 창 나타남
        if sp.get("pip", True) is False:   # 원본 화면을 처음 orig_secs 뒤엔 아예 안 보임(예: 원본 그림이 AI 생성) → 출처 배지만 오른쪽 위
            if sp.get("source") and small > 0:
                G.blit(f, _badge("출처 · " + str(sp["source"])), (S.W - 56, 118), small, "rt")
            small = 0
        if big > 0:
            tile = fr.convert("RGBA")
            tile.putalpha(self._mask.point(lambda v: int(v * big)))
            f.alpha_composite(tile, (self.vx, self.vy))
        if small > 0:
            px, py = S.W - self.pw - 56, 118
            tile = fr.resize((self.pw, self.ph_), Image.BILINEAR).convert("RGBA")
            tile.putalpha(self.pmask.point(lambda v: int(v * small)))
            f.alpha_composite(tile, (px, py))
            G.blit(f, _frame_line(self.pw, self.ph_), (px, py), small, "lt")
            if sp.get("source"):
                G.blit(f, _badge("출처 · " + str(sp["source"])), (px + self.pw, py + self.ph_ + 14), small, "rt")
        if sp.get("source") and big > 0:
            G.blit(f, _badge("출처 · " + str(sp["source"])), (self.vx + self.vw - 22, self.vy + 22), 0.95 * big, "rt")
        if sp.get("who"):
            o = G.appear(tau, 0.25, 0.35)
            if o > 0:
                G.blit(f, _who(str(sp["who"])), (100 - (1 - o) * 30, S.H - 330), o, "lb")
        if sp.get("bgv", {}).get("credit"):
            G.blit(f, _credit(sp["bgv"]["credit"]), (40, S.H - 30), 0.9, "lb")

    def draw(self, f, t):
        if self.bgdir is not None:
            return self._draw_bgv(f, t)
        f.paste(self._bg(), (0, 0))
        tau = t - self.clip_t0
        idx = int(tau * S.FPS + 1e-6) + 1 if tau > 0 else 1
        fr = self._frame(idx)
        if tau < 0.3:   # 내레이션 동안: 첫 화면 정지 + 어둡게 → 클립 시작 직전 0.3초에 밝아짐
            k = 1.0 if not self.narration else G.clamp((tau + 0.3) / 0.3)
            if k < 1:
                fr = ImageEnhance.Brightness(fr).enhance(0.42 + 0.58 * k)
        tile = fr.convert("RGBA")
        tile.putalpha(self._mask)
        f.alpha_composite(tile, (self.vx, self.vy))
        f.alpha_composite(_frame_line(self.vw, self.vh), (self.vx, self.vy))
        if self.narration and tau < 0:   # 정지 화면 가운데 작은 '재생' 표시
            G.blit(f, _play_icon(), (self.vx + self.vw / 2, self.vy + self.vh / 2), 0.85, "mm")
        sp = self.spec
        if sp.get("source"):
            by = self.vy + (54 if (not S.WIS and self.channel.get("disclaimer_corner")) else 22)   # 오른쪽 위 면책 글자와 안 겹치게
            if sp.get("badge_pos") == "tl":
                G.blit(f, _badge("출처 · " + str(sp["source"])), (self.vx + 22, by), 0.95, "lt")
            else:
                G.blit(f, _badge("출처 · " + str(sp["source"])), (self.vx + self.vw - 22, by), 0.95, "rt")
        we = sp.get("who_early")   # 선택(12/13): 내레이션 도중 이 초(장면 시작 기준)부터 이름표를 미리 띄움 → 긴 도입 동안 정지 화면 방지
        if sp.get("who") and (tau >= 0 or (we is not None and t >= float(we))):
            wd = float(sp.get("who_dur", 3.5))
            wa = float(sp.get("who_at", 0.25))   # 선택(1/2): 이름표 뜨는 시각(클립 기준 초) — 진행자가 먼저 말하는 클립에서 본인 차례에 맞춤
            o = (G.appear(tau, wa, 0.35) if we is None else G.appear(t, float(we), 0.35)) * (1 - G.appear(tau, wa + wd, 0.4))
            if o > 0:
                if sp.get("who_pos") == "tl":   # 선택(1/2): 원본 아래쪽 방송 자막 띠와 겹칠 때 왼쪽 위(채널 로고 아래)로
                    G.blit(f, _who(str(sp["who"])), (self.vx + 40 - (1 - o) * 30, self.vy + 150), o, "lt")
                else:
                    G.blit(f, _who(str(sp["who"])), (self.vx + 40 - (1 - o) * 30, self.vy + self.vh - 190), o, "lb")


@lru_cache(maxsize=4)
def _round_mask(w, h, r):
    k = 3   # 둥근 모서리 안티앨리어싱
    m = Image.new("L", (w * k, h * k), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w * k - 1, h * k - 1), radius=r * k, fill=255)
    return m.resize((w, h), Image.LANCZOS)


@lru_cache(maxsize=4)
def _frame_line(w, h):
    k = 2
    im = Image.new("RGBA", (w * k, h * k), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle((0, 0, w * k - 1, h * k - 1), radius=22 * k, outline=(255, 255, 255, 46), width=2 * k)
    return im.resize((w, h), Image.LANCZOS)


@lru_cache(maxsize=16)
def _badge(text):
    return G.pill(text, "SemiBold", 24, (232, 234, 240), (10, 12, 18, 200), pad=(18, 8))


@lru_cache(maxsize=8)
def _credit(text):
    return G.text_img(text, "SemiBold", 18, (255, 255, 255, 140))


@lru_cache(maxsize=1)
def _play_icon():
    k, r = 3, 54
    im = Image.new("RGBA", (2 * r * k, 2 * r * k), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse((0, 0, 2 * r * k - 1, 2 * r * k - 1), fill=(0, 0, 0, 150), outline=(255, 255, 255, 200), width=3 * k)
    c = r * k
    d.polygon([(c - 14 * k, c - 22 * k), (c - 14 * k, c + 22 * k), (c + 24 * k, c)], fill=(255, 255, 255, 230))
    return im.reduce(k)


@lru_cache(maxsize=8)
def _who(text):
    name, _, role = (x.strip() for x in text.partition("·"))
    a = G.text_img(name, "ExtraBold", 40, (255, 255, 255))
    b = G.text_img(role, "Medium", 26, (205, 210, 220)) if role else None
    w = max(a.width, b.width if b else 0) + 56
    h = a.height + (b.height + 6 if b else 0) + 28
    im = G.panel(w, h, (8, 10, 16), 12, alpha=210)
    ImageDraw.Draw(im).rounded_rectangle((0, 0, 7, h - 1), radius=3, fill=S.GOLD + (255,))
    im.alpha_composite(a, (32, 12))
    if b:
        im.alpha_composite(b, (32, 12 + a.height + 6))
    return im


def wav_frames(path):
    with wave.open(str(path), "rb") as w:
        return w.getnframes(), w.getframerate(), w.getnchannels(), w.readframes(w.getnframes())
