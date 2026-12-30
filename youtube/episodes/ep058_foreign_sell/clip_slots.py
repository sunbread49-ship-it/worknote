"""원음 클립 자리표시 (12/21 외국인 순매도 특별편 · PD수첩형 초안) → assets/foreign_raw/fx_clip1~5.mp4 (1280x720 · 30fps · AAC 48k 스테레오)
드라이브에 원본을 올려 주면 `python3 clip_slots.py <원본 폴더>`로 CUTS 를 고쳐 다시 자른다(파일 이름에 YouTube ID가 들어가게).
합계 71초(12 + 18 + 15 + 14 + 12) · 첫 클립은 0:0x(첫 장면 바로 뒤) · 클립 앞 예고 멘트 없음.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
FB = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
PORTRAIT = ("split[a][b];[a]scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,boxblur=24:2,eq=brightness=-0.18[bg];"
            "[b]scale=-2:720:flags=lanczos[fg];[bg][fg]overlay=(W-w)/2:0")   # 세로 원본(쇼츠형 1080x1920) → 가운데 세로 화면 + 양옆 흐린 같은 화면
# 번호: (원본 ID · 파일 이름에 들어갈 표식, 시작 초, 길이 초, 화면 처리) — ★ 시작 초는 원본을 받은 뒤 받아쓰기(STT)로 확정(지금은 추정 · 앵커 구간 피함)  — 12/21 사용자 드라이브 원본(1GxOIW9l9mNO5HW66w19jzTBytVd4D8W5) 4개 → faster-whisper medium 단어 타임코드로 구간 확정 · 합계 71.8초
FIT = "scale=1280:720:force_original_aspect_ratio=decrease:flags=lanczos,pad=1280:720:(ow-iw)/2:(oh-ih)/2"
CUTS = {1: ("zRgaOaz2X6k", 15.0, 12.0, FIT),   # YTN '장중 200만닉스 붕괴...코스피 급락에 매도 사이드카' — 이번 연속 매도 첫날 12/4 추정(날짜 확인 필요) · 딜링룸 · 거래소 현장 화면 · 스튜디오 앵커 첫 구간 뺌
        2: ("AVIrUDEw5Gs", 52.0, 22.3, FIT),   # AP 'Interviews with staff who have been let go, boxes being moved'(2008.9.15 리먼 브라더스 런던 카나리 워프 · Evening Standard 'BLACK MONDAY') — 12/23 faster-whisper: 0:54.1 'how are you feeling?' · 'How do you think?' · 1:04.7~1:14.0 신입 'career halted at the first hurdle' · 원음 영어 → 우리 자막 · 음악 없음
        3: ("X-dbADLlP7c", 12.0, 15.0, FIT),   # MBC '한국거래소, 유가증권시장 거래 일시 정지 (2020.03.19/12MBC뉴스)' — 앵커 멘트 뒤 현장(거래소 · 딜링룸) 구간 · 한국어 원음(우리 자막 X)
        4: ("GMtpAzu3Lfs", 10.0, 14.0, FIT),   # KBS '코스피 장중 6,000선 밑으로…'매도 사이드카' 발동 / KBS 2026.10.13.' — 직전 연속 매도 11일째 날 · 현장 구간 · 한국어 원음
        5: ("zn0dsniNM8Q", 0.0, 12.0, PORTRAIT)}   # CNBC 쇼츠 'Micron CEO: 'We cannot fulfill' demand for memory chips'(산제이 메로트라 · 2026.10 추정) · 세로 원본 · 영어 → 우리 자막
LEN = {k: v[2] for k, v in CUTS.items()}


def recut(src_dir):
    """드라이브 원본 폴더(파일 이름에 YouTube ID 포함)에서 CUTS 를 다시 자른다."""
    for k, (vid, ss, dur, vf) in CUTS.items():
        src = next((p for p in sorted(Path(src_dir).iterdir()) if vid in p.name and p.suffix in (".mp4", ".mkv", ".webm", ".mov")), None)
        if src is None:
            print("원본 없음:", vid)
            continue
        out = ROOT / "assets/foreign_raw" / f"fx_clip{k}.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-i", str(src), "-t", str(dur), "-vf", f"{vf},fps=30,format=yuv420p",
                        "-af", f"afade=t=in:d=0.1,afade=t=out:st={dur - 0.2:.2f}:d=0.2,aresample=48000", "-ac", "2",
                        "-c:v", "libx264", "-crf", "20", "-c:a", "aac", "-b:a", "160k", "-map", "0:v:0", "-map", "0:a:0", str(out)], check=True)
        print("실제 컷 →", out)


if len(sys.argv) > 1:
    recut(sys.argv[1])
for k in CUTS:
    out = ROOT / "assets/foreign_raw" / f"fx_clip{k}.mp4"
    if out.exists() and out.stat().st_size > 200_000:
        continue
    im = Image.new("RGB", (1280, 720), (11, 30, 34))
    d = ImageDraw.Draw(im)
    d.rectangle((8, 8, 1271, 711), outline=(194, 49, 59), width=8)
    d.text((640, 290), f"클립 {k} 자리", font=ImageFont.truetype(FB, 104), fill=(234, 241, 235), anchor="mm")
    d.text((640, 440), (f"youtu.be/{CUTS[k][0]}" if "_" not in CUTS[k][0] else CUTS[k][0]) + f" · {CUTS[k][1]}초부터", font=ImageFont.truetype(FB, 32), fill=(234, 241, 235), anchor="mm")
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "f.png"
        im.save(p)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-i", str(p), "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                        "-t", str(LEN[k]), "-r", "30", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(out)], check=True)
    print("자리표시 →", out)
