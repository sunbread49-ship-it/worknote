"""현장 클립 자리표시 (12/16 서빙고 · 한강 얼음 편) → assets/media/sb_clip1~3.mp4 (1280x720 · 무음 소리 트랙 · 길이 = LEN)
진짜 클립을 받으면 같은 파일명으로 덮어쓰면 된다(episode.yaml 머리말 '원음 클립' 링크 · 구간 참고). 200KB 넘는 파일(진짜 클립)은 건드리지 않음."""
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
FB = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
SLOTS = {1: ("클립 ① 자리", "YTN 사이언스 · 안동 석빙고 장빙제 재현  (oKroiq9Y2Js 0:12~0:26)"),
         2: ("클립 ② 자리", "YTN 사이언스 · 공성훈 교수 '6개월 지연'  (oKroiq9Y2Js 1:01~1:19)"),
         3: ("클립 ③ 자리", "2026.1.3 한강 첫 결빙 보도  (IlEkV3ghwAI 0:00~0:14)")}
LEN = {1: 18, 2: 18, 3: 14}
for k, (a, b) in SLOTS.items():
    out = ROOT / "assets/media" / f"sb_clip{k}.mp4"
    if out.exists() and out.stat().st_size > 200_000:
        continue
    im = Image.new("RGB", (1280, 720), (29, 74, 102))
    d = ImageDraw.Draw(im)
    d.rectangle((8, 8, 1271, 711), outline=(194, 49, 59), width=8)
    d.text((640, 290), a, font=ImageFont.truetype(FB, 104), fill=(234, 241, 235), anchor="mm")
    d.text((640, 440), b, font=ImageFont.truetype(FB, 32), fill=(234, 241, 235), anchor="mm")
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "f.png"
        im.save(p)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-i", str(p), "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                        "-t", str(LEN[k]), "-r", "30", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(out)], check=True)
    print("자리표시 →", out)
