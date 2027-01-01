"""ep059 QLD 폭락일 — 원음 클립 자리표시 → assets/foreign_raw/qd_clip1~5.mp4 (1280x720 · 30fps · 무음 AAC 48k 스테레오)
이 환경은 googlevideo(영상 스트림)가 막혀 원본을 못 받음 → 사용자가 드라이브에 원본을 올려 주면
`python3 episodes/ep059_qld_crash_day/clip_slots.py <원본 폴더>` 로 CUTS 구간을 실제로 자른다(파일 이름에 YouTube ID가 들어가게).
구간(시작 · 길이)은 영상 제목 · 길이만 보고 잡은 후보 — 받은 뒤 받아쓰기(faster-whisper)로 말 한 덩어리 끝에 맞춰 다시 정한다. 자막도 그때 실제 발언으로만.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
FB = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
VF = "scale=1280:720:force_original_aspect_ratio=decrease:flags=lanczos,pad=1280:720:(ow-iw)/2:(oh-ih)/2"
# 번호: (YouTube ID, 시작 초(후보), 길이 초, 설명)
CUTS = {1: ("HPuN9RYin-M", 0.0, 18.0, "CNBC Television 'Stocks halted for 15 minutes at open after S&P 500 drops 7%' (3:05 · 2020.3 · 3/9 · 3/12 · 3/16 중 어느 날인지 확인)"),
        2: ("m2_4UQcThlU", 0.0, 18.0, "Channel 10 'On this day | 15th April 2000 | Wall Street stockmarket crash' (1:55 · 2000.4.14 폭락 보도)"),
        3: ("c0p3VaNH8uY", 0.0, 16.0, "CNBC Television 'Market sell-off: Stocks sink on hotter-than-expected CPI report' (10:58 · 2022.9.13)"),
        4: ("_2WjdtclQJI", 0.0, 16.0, "CBS News 'S&P head details U.S. credit rating downgrade' (1:44 · 2011.8)"),
        5: ("Kpev-Lb0EAg", 0.0, 18.0, "Big Think 'Daniel Kahneman: Why We Make Bad Decisions About Money' (3:57)")}
LEN = {k: v[2] for k, v in CUTS.items()}


def recut(src_dir):
    for k, (vid, ss, dur, _) in CUTS.items():
        src = next((p for p in sorted(Path(src_dir).iterdir()) if vid in p.name and p.suffix in (".mp4", ".mkv", ".webm", ".mov")), None)
        if src is None:
            print("원본 없음:", vid)
            continue
        out = ROOT / "assets/foreign_raw" / f"qd_clip{k}.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-i", str(src), "-t", str(dur), "-vf", f"{VF},fps=30,format=yuv420p",
                        "-af", f"afade=t=in:d=0.1,afade=t=out:st={dur - 0.2:.2f}:d=0.2,aresample=48000", "-ac", "2",
                        "-c:v", "libx264", "-crf", "20", "-c:a", "aac", "-b:a", "160k", "-map", "0:v:0", "-map", "0:a:0", str(out)], check=True)
        print("실제 컷 →", out)


if len(sys.argv) > 1:
    recut(sys.argv[1])
(ROOT / "assets/foreign_raw").mkdir(parents=True, exist_ok=True)
for k in CUTS:
    out = ROOT / "assets/foreign_raw" / f"qd_clip{k}.mp4"
    if out.exists() and out.stat().st_size > 200_000:
        continue
    im = Image.new("RGB", (1280, 720), (7, 11, 10))
    d = ImageDraw.Draw(im)
    d.rectangle((8, 8, 1271, 711), outline=(255, 59, 59), width=8)
    d.text((640, 270), f"원음 클립 {k} 자리", font=ImageFont.truetype(FB, 96), fill=(238, 243, 240), anchor="mm")
    d.text((640, 410), f"youtu.be/{CUTS[k][0]} · {CUTS[k][1]:.0f}초부터 {CUTS[k][2]:.0f}초(후보)", font=ImageFont.truetype(FB, 36), fill=(255, 197, 61), anchor="mm")
    d.text((640, 480), CUTS[k][3][:46], font=ImageFont.truetype(FB, 26), fill=(200, 210, 205), anchor="mm")
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "f.png"
        im.save(p)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-i", str(p), "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                        "-t", str(LEN[k]), "-r", "30", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(out)], check=True)
    print("자리표시 →", out)
