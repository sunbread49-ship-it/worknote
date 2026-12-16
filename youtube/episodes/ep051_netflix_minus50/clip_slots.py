"""원음 클립 자리표시 (12/14 초안 · 4자리 + 예비 1) → assets/foreign_raw/nf_raw_<이름>.mp4 (1280x720 · 무음 오디오 트랙)
사용자가 드라이브로 진짜 영상을 주면 같은 이름으로 잘라 덮어쓰고 episode.yaml 의 start/end · subs 시각을 실제 발언(STT)에 맞춘다."""
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
FB = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
RAW = {"randolph": ("원음 ① 자리 · 블록버스터가 웃었다", "마크 랜돌프(넷플릭스 공동 창업자) 인터뷰 (약 12초)", 12),
       "ackman": ("원음 ② 자리 · 애크먼 '제가 틀렸습니다'", "CNBC 2022.4.21 · 넷플릭스 전량 매도 다음 날 (약 12초)", 12),
       "qwikster": ("원음 ③ 자리 · 헤이스팅스 2011 사과 영상", "2011.9.19 헤이스팅스 · 렌디치 '퀵스터' 발표 영상 (약 12초)", 12),
       "q3": ("원음 ④ 자리 · 2026 3분기 실적 인터뷰", "2026.10.20 넷플릭스 실적 인터뷰 · 광고 목표 하향 (약 12초)", 12),
       "wbd": ("원음 ⑤ 자리 (예비) · 워너 인수 포기", "2026.2.26~27 CNBC 등 · 넷플릭스 워너 인수전 철수 (약 10초)", 10)}
for k, (a, b, sec) in RAW.items():
    out = ROOT / "assets/foreign_raw" / f"nf_raw_{k}.mp4"
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists() and out.stat().st_size > 300_000:   # 진짜 영상이면 건드리지 않음(자리표시는 약 70KB · 12/16 퀵스터 실제 컷 1MB라 2MB 기준 → 300KB)
        continue
    im = Image.new("RGB", (1280, 720), (20, 22, 28))
    d = ImageDraw.Draw(im)
    d.rectangle((10, 10, 1269, 709), outline=(245, 197, 66), width=6)
    d.text((640, 300), a, font=ImageFont.truetype(FB, 56), fill=(245, 197, 66), anchor="mm")
    d.text((640, 420), b, font=ImageFont.truetype(FB, 36), fill=(230, 230, 230), anchor="mm")
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "f.png"
        im.save(p)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-i", str(p), "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                        "-t", str(sec), "-r", "30", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(out)], check=True)
    print("원음 자리표시 →", out)
