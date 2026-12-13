"""현장 클립 자리표시 (12/14 불닭 · 삼양식품 편) → assets/media/bd_clip1~6.mp4 (1280x720 · 무음 소리 트랙 · 길이 = LEN)
진짜 클립을 받으면 같은 파일명으로 덮어쓰면 된다(episode.yaml 머리말 '원음 클립' 링크 · 구간 참고). 200KB 넘는 파일(진짜 클립)은 건드리지 않음."""
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
FB = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
SLOTS = {1: ("클립 ① 자리", "JTBC 2025.5 · 외국인 시식 'so good but so spicy'  (PT4wvZVZuUc 0:41~0:47)"),
         2: ("클립 ② 자리", "KBS 2025.11.8 · 옛 라면 광고 '형님 먼저'  (m5gfkOx3pRw 0:37~0:43)"),
         3: ("클립 ③ 자리", "YTN 이게머니 · 전중윤 1997.8.26 인터뷰  (lNME03G0pXk 2:54~3:17)"),
         4: ("클립 ④ 자리", "영국남자 2017 · 핵불닭 도전 '화산 · 핵폭탄'  (N3Vced3Mq3w 1:00~1:22)"),
         5: ("클립 ⑤ 자리", "AP 2024.6 · 코펜하겐 손님  (hZuQ6fAau9k 0:46~1:00)"),
         6: ("클립 ⑥ 자리", "KBS 2025.11.8 · 김정수 삼양1963 발표  (m5gfkOx3pRw 0:26~0:37)")}
LEN = {1: 6, 2: 6, 3: 23, 4: 14, 5: 14, 6: 10.5}
for k, (a, b) in SLOTS.items():
    out = ROOT / "assets/media" / f"bd_clip{k}.mp4"
    if out.exists() and out.stat().st_size > 200_000:
        continue
    im = Image.new("RGB", (1280, 720), (36, 34, 32))
    d = ImageDraw.Draw(im)
    d.rectangle((8, 8, 1271, 711), outline=(211, 38, 28), width=8)
    d.text((640, 290), a, font=ImageFont.truetype(FB, 104), fill=(211, 38, 28), anchor="mm")
    d.text((640, 440), b, font=ImageFont.truetype(FB, 34), fill=(235, 232, 225), anchor="mm")
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "f.png"
        im.save(p)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-i", str(p), "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                        "-t", str(LEN[k]), "-r", "30", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(out)], check=True)
    print("자리표시 →", out)
