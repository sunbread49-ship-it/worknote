"""현장 클립 자리표시 (12/17 패딩 편) → assets/media/pd_clip1~3 · 5.mp4 (1280x720 · 무음 소리 트랙 · 길이 = LEN)
진짜 클립을 받으면 같은 파일명으로 덮어쓰면 된다(episode.yaml 머리말 '원음 클립' 링크 · 구간 참고). 200KB 넘는 파일(진짜 클립)은 건드리지 않음."""
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
FB = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
SLOTS = {1: ("클립 ① 자리", "2017.11.18 JTBC 평창 롱패딩 몸싸움 · 새벽 줄  (zqqt6y6Iok8 0:18 · 약 18초)"),
         2: ("클립 ② 자리", "1922 에베레스트 원정대 · 얇은 옷  (2iGisXyCAAs 2:08 · 약 16초)"),
         3: ("클립 ③ 자리", "IDFL 필파워 측정 · 젓가락 · 누름 뚜껑  (JYictFbAOAY 0:12 · 약 18초)"),
         5: ("클립 ⑤ 자리", "tvN 롤러코스터2 등골브레이커 패딩 가격표  (9UVjZe3jUiQ 3:10 · 약 13초)")}
LEN = {1: 18.0, 2: 16.3, 3: 18.2, 5: 13.3}   # 12/17 실제 컷 파일 길이 · ④ 물 실험은 원본 없어 뺌
for k, (a, b) in SLOTS.items():
    out = ROOT / "assets/media" / f"pd_clip{k}.mp4"
    if out.exists() and out.stat().st_size > 200_000:
        continue
    im = Image.new("RGB", (1280, 720), (31, 51, 80))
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
