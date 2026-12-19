"""현장 클립 자리표시 만들기 (12/13 초안 · 13자리) → assets/media/nw_clip1~13.mp4 (8초 · 640x360 · 소리 없음)
진짜 클립을 받으면 같은 파일명으로 덮어쓰면 된다(월가 전망 편과 같은 ffmpeg 방식 · episode.yaml 머리말 · 클립목록.txt 참고)."""

import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
FB = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
SLOTS = {1: ("현장 ① 자리", "타임스스퀘어 새해 볼 드롭 · 2016"),
         2: ("현장 ② 자리", "2016.1.4 중국 증시 서킷브레이커"),
         3: ("현장 ③ 자리", "소로스 · 2016.1.7 스리랑카 포럼"),
         4: ("현장 ④ 자리", "월가 '새해 첫 5거래일' 보도"),
         5: ("현장 ⑤ 자리", "2008.1.22 연준 긴급 금리 인하"),
         6: ("현장 ⑥ 자리", "2008.9 리먼 직원 상자 들고 퇴근"),
         7: ("현장 ⑦ 자리", "허시 · 주식 트레이더 연감 '1월 지표'"),
         8: ("현장 ⑧ 자리", "1991.1.16 부시 대통령 대국민 연설"),
         9: ("현장 ⑨ 자리", "1991.1.17 개전 다음 날 증시 급등"),
         10: ("현장 ⑩ 자리", "2001.1.3 그린스펀 깜짝 인하 · 나스닥"),
         11: ("현장 ⑪ 자리", "2019.1.4 파월 · 옐런 · 버냉키 패널"),
         12: ("현장 ⑫ 자리", "2000.1.1 Y2K 자정 뉴스"),
         13: ("현장 ⑬ 자리", "뉴욕 거래소 새해 첫 개장 벨")}
REAL = set()   # 진짜 클립을 받으면 번호를 넣는다
for k, (a, b) in SLOTS.items():
    out = ROOT / "assets/media" / f"nw_clip{k}.mp4"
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

# ── 12/13 v2: 원음 구간(실제 발언 소리 + 한글 자막 · 그동안 내레이션 쉼) 자리표시 → assets/foreign_raw/nw_raw_*.mp4 (1280x720 · 무음 오디오 트랙)
#    진짜 영상을 받으면 같은 이름으로 덮어쓰고 episode.yaml 의 start/end · subs 시각을 실제 발언에 맞춘다
RAW = {"soros": ("원음 ③ 자리 · 소로스", "2016.1.7 콜롬보 경제 포럼 발언 (약 12초)", 12),
       "bush": ("원음 ⑧ 자리 · 부시 대통령", "1991.1.16 백악관 대국민 연설 첫 부분 (약 13초)", 13),
       "greenspan": ("원음 ⑩ 자리 · 그린스펀 깜짝 인하", "2001.1.3 당일 뉴스 보도 원음 (약 10초)", 10),
       "powell": ("원음 ⑪ 자리 · 파월 의장", "2019.1.4 전미경제학회 패널 '인내심' 발언 (약 8초)", 8)}
for k, (a, b, sec) in RAW.items():
    out = ROOT / "assets/foreign_raw" / f"nw_raw_{k}.mp4"
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists() and out.stat().st_size > 2_000_000:   # 진짜 영상이면 건드리지 않음
        continue
    im = Image.new("RGB", (1280, 720), (20, 22, 28))
    d = ImageDraw.Draw(im)
    for x in range(-720, 1280, 60):
        d.line((x, 720, x + 720, 0), fill=(30, 32, 40), width=20)
    d.rectangle((10, 10, 1269, 709), outline=(255, 178, 26), width=6)
    d.text((640, 300), a, font=ImageFont.truetype(FB, 80), fill=(255, 178, 26), anchor="mm")
    d.text((640, 420), b, font=ImageFont.truetype(FB, 40), fill=(230, 230, 230), anchor="mm")
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "f.png"
        im.save(p)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-i", str(p), "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                        "-t", str(sec), "-r", "30", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(out)], check=True)
    print("원음 자리표시 →", out)
