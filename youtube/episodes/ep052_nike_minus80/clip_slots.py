"""원음 클립 자리표시 (12/16 수정 · 4자리 + 예비 1 · ① 힐은 인트로 7초부터) → assets/foreign_raw/nk_raw_<이름>.mp4 (1280x720 · 무음 오디오 트랙)
사용자가 드라이브로 진짜 영상을 주면 같은 이름으로 잘라 덮어쓰고 episode.yaml 의 start/end · subs 시각을 실제 발언(STT)에 맞춘다."""
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
FB = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
RAW = {"banned": ("원음 ② 자리 · 에어 조던 1985 'Banned' 광고", "1985 나이키 TV 광고 원본 (약 12초)", 12),
       "knight98": ("원음 ③ 자리 · 필 나이트 1998 기자회견", "C-SPAN 1998.5.12 내셔널 프레스 클럽 연설 (약 12초)", 12),
       "hill": ("원음 ① 자리 · 엘리엇 힐 CNBC", "'Turnaround will take time' 인터뷰 · 날짜 확인 전 (약 12초)", 12),
       "q2": ("원음 ④ 자리 · 2026.12.17 2분기 실적", "실적 콜 · CNBC 등 보도 · 12/17 발표 뒤 확정 (약 10초)", 10),
       "worst": ("원음 ⑤ 자리 (예비) · 2024.6.28 역대 최악의 하루", "CNBC · 블룸버그 보도 (약 10초)", 10)}
for k, (a, b, sec) in RAW.items():
    out = ROOT / "assets/foreign_raw" / f"nk_raw_{k}.mp4"
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists() and out.stat().st_size > 300_000:   # 진짜 영상이면 건드리지 않음(자리표시는 약 70KB · 12/16 최악의 하루 실제 컷 1.2MB라 2MB 기준 → 300KB)
        continue
    im = Image.new("RGB", (1280, 720), (20, 22, 24))
    d = ImageDraw.Draw(im)
    d.rectangle((10, 10, 1269, 709), outline=(255, 194, 61), width=6)
    d.text((640, 300), a, font=ImageFont.truetype(FB, 52), fill=(255, 194, 61), anchor="mm")
    d.text((640, 420), b, font=ImageFont.truetype(FB, 36), fill=(230, 230, 230), anchor="mm")
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "f.png"
        im.save(p)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-i", str(p), "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                        "-t", str(sec), "-r", "30", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(out)], check=True)
    print("원음 자리표시 →", out)
