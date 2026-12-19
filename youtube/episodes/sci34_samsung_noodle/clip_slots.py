"""현장 클립 자리표시 (12/19 삼성 국수 가게 편) → assets/foreign_raw/sg_clip1~5.mp4 (1280x720 · 무음 · 길이 = LEN)
진짜 클립을 받으면 같은 파일명으로 덮어쓰면 된다(episode.yaml 머리말 링크). 200KB 넘는 파일(진짜 클립)은 건드리지 않음."""
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
FB = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
SLOTS = {1: ("클립 ① 자리", "KBS 2026.10.8 삼성 3분기 영업이익 107조  (youtu.be/HbO3BnCX10Y · 약 14초)"),
         2: ("클립 ② 자리", "1993 이건희 프랑크푸르트 육성  (youtu.be/Eyt_qTQT8HY · 약 15초)"),
         3: ("클립 ③ 자리", "삼성전자 107조 실적에도 빠진 주가  (youtu.be/Rzy8av2dP4c · 약 14초)"),
         4: ("클립 ④ 자리", "YTN 머스크 '삼성과 손잡다'  (youtu.be/KNJRDDixT_U · 약 12초)"),
         5: ("클립 ⑤ 자리", "삼성 첫 휴머노이드 CES 2027 예고  (youtu.be/lwW4ACTg0js · 약 12초)")}
LEN = {1: 14.0, 2: 15.0, 3: 14.0, 4: 12.0, 5: 12.0}   # 12/19 v2: ④는 비중 조정으로 영상에서 뺌(예비 자리) · 과거 클립 4개 → 현재 · 미래 클립(107조 뉴스 · 주가 · 머스크 · 휴머노이드) · 이건희 육성만 유지
for k, (a, b) in SLOTS.items():
    out = ROOT / "assets/foreign_raw" / f"sg_clip{k}.mp4"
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
