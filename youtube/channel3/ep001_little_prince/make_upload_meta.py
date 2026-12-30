# 3채널 ep001 업로드 메타 만들기: upload_meta.json(제목 · 설명 · 챕터 · 태그 · 예약) + captions.srt(한 줄 자막, 화면 자막과 같은 나누기)
#   python3 channel3/ep001_little_prince/make_upload_meta.py
# 챕터 · 자막 시각 = voice_map_v5_timing.json (최종 v5 렌더 기준 · v5 = v4에서 엔딩 컷만 "책 속의 밤이었습니다"로 재녹음)
import json, re, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
D = Path(__file__).parent
sys.path.insert(0, str(D.parents[1] / "tools"))
from thumb_v3_rescue import F_CELL  # noqa: E402  (render_v4.py와 같은 글꼴 · 같은 폭 기준)

W = "/home/user/worknote/morning_1206/3채널_어린왕자"
TM = json.load(open(D / "voice_map_v5_timing.json"))
SH = {s["id"]: s for s in TM["shots"]}

TITLE = "어린왕자 줄거리 · 결말 8분 정리, 어른이 돼서 다시 읽으면 다르게 보인다"
CHAPTERS = [  # (시작 컷, 이름)
    ("S01", "어른들은 왜 숫자부터 물을까"),
    ("S05", "모자 그림이 아니었다, 보아뱀 이야기"),
    ("S11", "사막에 나타난 아이, 양을 그려 줘요"),
    ("S22", "아주 작은 별과 장미 한 송이"),
    ("S31", "여섯 개의 별, 여섯 명의 어른"),
    ("S38", "지구, 노란 뱀과 오천 송이 장미"),
    ("S44", "여우가 알려 준 '길들인다'는 것"),
    ("S55", "사막의 우물, 그리고 이별"),
    ("S65", "결말, 아이는 왜 돌아갔을까"),
]


def mmss(t):
    t = int(t)
    return f"{t // 60}:{t % 60:02d}"


chap = "\n".join(f"{mmss(0 if i == 0 else SH[sid]['t0'])} {name}" for i, (sid, name) in enumerate(CHAPTERS))
DESC = f"""『어린 왕자』, 이름은 다 아는데 끝까지 읽어 보셨나요?
모자처럼 보이는 그림 한 장, 사막에 갑자기 나타난 아이, 투정 부리는 장미와 '길들인다'는 걸 알려 준 여우.
잠들기 전 8분, 줄거리부터 결말에 담긴 뜻까지 편안하게 들려 드립니다.

📖 챕터
{chap}

📚 원작: 『어린 왕자』(Le Petit Prince) · 앙투안 드 생텍쥐페리, 1943

※ 이 영상은 AI 이미지 · AI 음성으로 제작했습니다. 대본은 원작을 직접 읽고 썼습니다. (원작 삽화 · 번역본 문장은 쓰지 않았습니다)

🌙 책 속의 밤 · 매주 수요일 밤 8시, 새 이야기
잠들기 전, 고전 · 역사 · 전쟁 이야기 한 권

#어린왕자 #책속의밤 #오디오북"""

TAGS = ["어린왕자", "어린 왕자", "어린왕자 줄거리", "어린왕자 결말", "어린왕자 해석", "생텍쥐페리", "어린왕자 여우",
        "오디오북", "책 요약", "책 줄거리", "고전 문학", "잠잘 때 듣는", "수면 오디오북", "책 읽어주는 채널", "책속의밤"]

# ── 한 줄 자막(render_v4.subs와 같은 규칙) ──
fnt = ImageFont.truetype(F_CELL, 58)
_dr = ImageDraw.Draw(Image.new("RGB", (10, 10)))
L = lambda s: _dr.textlength(s, font=fnt)


def subs(t):
    out = []
    for sen in [p for p in re.split(r"(?<=[.?!])\s+", t) if p]:
        if L(sen) <= 1760:
            out.append(sen); continue
        cur = ""
        for p in [p for p in re.split(r"(?<=,)\s+", sen) if p]:
            c = (cur + " " + p).strip()
            if L(c) <= 1760: cur = c
            else:
                if cur: out.append(cur)
                cur = p
        if cur: out.append(cur)
    res = []
    for o in out:
        while L(o) > 1760:
            w = o.split(" "); h = len(w) // 2; res.append(" ".join(w[:h])); o = " ".join(w[h:])
        res.append(o)
    m = []
    for o in res:
        if m and (len(o) <= 6 or len(m[-1]) <= 6) and L(m[-1] + " " + o) <= 1760: m[-1] += " " + o
        else: m.append(o)
    return m


def ts(t):
    ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


cues = []
for s in TM["shots"]:
    ss = subs(s["t"]); tot = sum(len(x) for x in ss); acc = 0; dur = s["end"] - s["start"]
    for k, x in enumerate(ss):
        a = s["start"] + acc / tot * dur; acc += len(x); b = s["start"] + acc / tot * dur
        if k == len(ss) - 1:
            b = min(s["end"] + 0.2, s["t1"] - 0.05)
        cues.append((a, b, x))
(D / "captions.srt").write_text("".join(f"{i}\n{ts(a)} --> {ts(b)}\n{x}\n\n" for i, (a, b, x) in enumerate(cues, 1)), encoding="utf-8")

# 고정 댓글(사용자 12/28: 앞으로 고정 댓글 = 다른 영상 링크 소개) — 첫 편이라 우리 영상이 없어 다음 편 예고 + 재생목록 링크
_pl = D.parents[1] / "book_playlists.json"
PL = (json.loads(_pl.read_text()) if _pl.exists() else {}).get("고전 문학", "{고전 문학 재생목록 ID}")
PIN = f"""🌙 책 속의 밤 첫 번째 이야기, 『어린 왕자』였습니다.
다음 주 수요일(1/6) 밤 8시, 두 번째 책이 이어집니다.

📚 고전 문학 모아 듣기 ▶ https://www.youtube.com/playlist?list={PL}
이름은 다 알지만 끝까지 못 읽은 고전, 매주 한 권씩 여기에 쌓아 둘게요."""

meta = {
    "channel": "book", "title": TITLE, "description": DESC, "tags": TAGS, "category": 27, "language": "ko",
    "file": f"{W}/어린왕자_본편_v5.mp4",   # render_v5.py 출력 = 원본(crf 23 · AAC 128k) — 따로 고화질본 없음
    "thumbnail": f"{W}/썸네일_A.jpg", "thumbnail_tests": [f"{W}/썸네일_B.jpg", f"{W}/썸네일_C.jpg"],
    "captions": "captions.srt", "publish_at": "2026-12-30T20:00:00+09:00", "playlist": "고전 문학",
    "made_for_kids": False, "synthetic_media": True,
    "pinned_comment": PIN,
    "duration": round(TM["total"], 1), "chapters": chap.splitlines(),
}
(D / "upload_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(TITLE, len(TITLE), "자 · 설명", len(DESC), "자 · 자막", len(cues), "줄")
print(chap)
