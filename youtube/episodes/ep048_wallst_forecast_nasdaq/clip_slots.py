"""현장 클립 자리표시 만들기 (12/12 v2 · 인물 7 + 나스닥 벨 + 2027 뉴스 = 9자리 + 시장 분위기 3자리) → assets/media/wf_clip1~12.mp4 (8초 · 640x360 · 소리 없음)
진짜 클립을 받으면 같은 파일명으로 덮어쓰면 된다(닌텐도 리메이크와 같은 ffmpeg 방식 · yaml 머리말 참고)."""
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
FB = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
SLOTS = {1: ("현장 ① 자리", "그랜섬 · 2022.1 '슈퍼버블' 인터뷰"),
         2: ("현장 ② 자리", "머스크 · 2022.5.16 All-In Summit"),
         3: ("현장 ③ 자리", "다이먼 · 2022.6.1 '허리케인'"),
         4: ("현장 ④ 자리", "버리 'Sell' 보도 뉴스 · 2023.2"),
         5: ("현장 ⑤ 자리", "캐시 우드 · 2021.11 CNBC"),
         6: ("현장 ⑥ 자리", "달리오 · 2020.1 다보스 CNBC"),
         7: ("현장 ⑦ 자리", "버핏 · 버크셔 주주총회"),
         8: ("현장 ⑧ 자리", "나스닥 마켓사이트 · 벨"),
         9: ("현장 ⑨ 자리", "2026.12 · 2027 전망 뉴스"),
         10: ("현장 ⑩ 자리", "2022 급락 날 · 뉴욕 거래소 트레이더"),
         11: ("현장 ⑪ 자리", "2023 챗GPT · AI 열풍 뉴스"),
         12: ("현장 ⑫ 자리", "2022.10.27 크레이머 메타 사과")}
REAL = {1, 2, 3, 4, 5, 7, 8}   # 12/12 v3: 사용자 영상에서 잘라 넣은 진짜 클립 (episode.yaml 머리말 '현장 클립 12자리' 참고) → 자리표시로 덮지 않음
for k, (a, b) in SLOTS.items():
    out = ROOT / "assets/media" / f"wf_clip{k}.mp4"
    if k in REAL or (out.exists() and out.stat().st_size > 200_000):   # 진짜 클립이 이미 있으면 건드리지 않음
        continue
    im = Image.new("RGB", (640, 360), (38, 40, 48))
    d = ImageDraw.Draw(im)
    for x in range(-360, 640, 40):
        d.line((x, 360, x + 360, 0), fill=(48, 50, 60), width=14)
    d.rectangle((6, 6, 633, 353), outline=(245, 197, 66), width=4)
    d.text((320, 140), a, font=ImageFont.truetype(FB, 52), fill=(245, 197, 66), anchor="mm")
    d.text((320, 220), b, font=ImageFont.truetype(FB, 28), fill=(230, 230, 230), anchor="mm")
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "f.png"
        im.save(p)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-i", str(p), "-t", "8", "-r", "30", "-c:v", "libx264",
                        "-pix_fmt", "yuv420p", "-an", str(out)], check=True)
    print("자리표시 →", out)
