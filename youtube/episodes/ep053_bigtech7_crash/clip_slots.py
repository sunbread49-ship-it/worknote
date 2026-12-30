"""현장 클립 자리표시 (12/17 빅테크 7 편) → assets/foreign_raw/m7_clip1~5.mp4 (1280x720 · 무음 소리 트랙 · 길이 = LEN)
진짜 클립을 받으면 같은 파일명으로 덮어쓰면 된다(episode.yaml 머리말 '원음 클립' 링크 · 구간 참고). 200KB 넘는 파일(진짜 클립)은 건드리지 않음."""
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
FB = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
SLOTS = {1: ("클립 ① 자리", "Meta Connect 2021.10.28 저커버그 '오늘부터 Meta' + 'metaverse first'  (Uvufun6xer8 · 약 20초)"),
         2: ("클립 ② 자리", "NVIDIA GTC 2023.3.21 젠슨 황 'iPhone moment of AI'  (DiGB5uAYKAg 9:49 · 약 20초)"),
         3: ("클립 ③ 자리", "메타 2022 4분기 실적 콜 2023.2.1 'Year of Efficiency'  (w8I3RuPQVi0 0:58 · 약 13초)"),
         4: ("클립 ④ 자리", "CNBC 2022.10.27 짐 크레이머 메타 사과  (5N1hTOWQ8lQ 0:24.5 · 약 15초)"),
         5: ("클립 ⑤ 자리", "Tesla We, Robot 2024.10.10 머스크 로보택시  (ZTrebszENNw 0:17 · 약 15초)")}
LEN = {1: 20.2, 2: 20.4, 3: 13.0, 4: 14.9, 5: 15.0}   # 12/17 실제 컷 파일 길이 (episode.yaml start/end 는 그 안에서 고름) · ④ 크레이머 = 5N1hTOWQ8lQ 0:24.5~0:39.4(드라이브 재업로드)
for k, (a, b) in SLOTS.items():
    out = ROOT / "assets/foreign_raw" / f"m7_clip{k}.mp4"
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
