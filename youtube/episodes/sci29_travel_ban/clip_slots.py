"""현장 클립 자리표시 (12/15 해외여행 자유화 편) → assets/media/tv_clip1~5.mp4 (1280x720 · 무음 소리 트랙 · 길이 = LEN)
진짜 클립을 받으면 같은 파일명으로 덮어쓰면 된다(episode.yaml 머리말 '원음 클립' 링크 · 구간 참고). 200KB 넘는 파일(진짜 클립)은 건드리지 않음."""
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
FB = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
SLOTS = {1: ("클립 ① 자리", "KBS 뉴스9 1987.7.29 · '45세 이상 9월 1일부터'  (xsiW1iwETWk 0:27~0:33)"),
         2: ("클립 ② 자리", "KBS 뉴스9 1989.7.10 · '관광 목적 4배'  (xsiW1iwETWk 4:06~4:18)"),
         3: ("클립 ③ 자리", "KBS 김포공항 60년 · 1987 '배웅 20~30명'  (jYnS3h5uVq4 22:41~22:58)"),
         4: ("클립 ④ 자리", "국가기록원 소양교육 영상 · '붉은 마수'  (xsiW1iwETWk 2:37~2:47)"),
         5: ("클립 ⑤ 자리", "KBS 1988.11.7 공항 인터뷰 · '제주 대신 해외'  (c6TT-dPKmC8 0:15~0:20)")}
LEN = {1: 6, 2: 12, 3: 17, 4: 10, 5: 5.5}
for k, (a, b) in SLOTS.items():
    out = ROOT / "assets/media" / f"tv_clip{k}.mp4"
    if out.exists() and out.stat().st_size > 200_000:
        continue
    im = Image.new("RGB", (1280, 720), (24, 40, 34))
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
