"""현장 클립 자리표시 (12/13 사라진 신정 연휴 편) → assets/media/sl_clip1~12.mp4 (1280x720 · 원음 자리는 무음 소리 트랙 포함 · 길이 = LEN)
진짜 클립을 받으면 같은 파일명으로 덮어쓰면 된다(닌텐도 리메이크 · 월가 편과 같은 ffmpeg 방식 · episode.yaml 머리말 · 클립목록.txt 참고)."""
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
FB = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
SLOTS = {1: ("클립 ① 자리", "1980년대 구정 귀성 · 기차역 인파 (뉴스)"),
         2: ("클립 ② 자리", "1901 서울 · 버튼 홈즈 촬영 옛 영상"),
         3: ("클립 ③ 자리", "일본 1월 1일 하쓰모데 · 메이지 신궁 인파"),
         4: ("클립 ④ 자리", "대한뉴스 1950~60년대 신정 · 신년 하례"),
         5: ("클립 ⑤ 자리", "대한뉴스 1970년대 구정 귀성 · 서울역"),
         6: ("클립 ⑥ 자리", "대한뉴스 '이중과세 말자' 신정 권장"),
         7: ("클립 ⑦ 자리", "1985 '민속의 날' 첫 공휴일 뉴스"),
         8: ("클립 ⑧ 자리", "1989 첫 사흘 설 연휴 · 귀성 전쟁 뉴스"),
         9: ("클립 ⑨ 자리", "1998.12 공휴일 개정 · 1월 2일 제외 뉴스"),
         10: ("클립 ⑩ 자리", "중국 춘절 귀성 · 기차역 인파(춘윈)"),
         11: ("클립 ⑪ 자리", "2026 설 연휴 귀성길 고속도로 뉴스"),
         12: ("클립 ⑫ 자리", "1980년대 설날 세배 · 떡국 옛 영상")}
LEN = {1: 14, 4: 12, 5: 15, 6: 12, 7: 12, 8: 14, 9: 10, 10: 8, 11: 10, 12: 10}   # 원음(quote) 구간 길이(초) · 나머지는 8초 무음 겹침 클립
REAL = {1, 2, 3, 4, 7, 10, 11, 12}   # 12/13 진짜 클립으로 교체 끝 · 5 · 6 · 8 · 9 는 클립 없음 → 장면에서 뺌(자리표시 만들지 않음)
for k, (a, b) in SLOTS.items():
    if k in (5, 6, 8, 9):
        continue
    out = ROOT / "assets/media" / f"sl_clip{k}.mp4"
    if k in REAL or (out.exists() and out.stat().st_size > 200_000):
        continue
    im = Image.new("RGB", (1280, 720), (36, 34, 32))
    d = ImageDraw.Draw(im)
    for x in range(-720, 1280, 60):
        d.line((x, 720, x + 720, 0), fill=(46, 44, 42), width=22)
    d.rectangle((8, 8, 1271, 711), outline=(216, 41, 47), width=8)
    d.text((640, 300), a, font=ImageFont.truetype(FB, 104), fill=(216, 41, 47), anchor="mm")
    d.text((640, 440), b, font=ImageFont.truetype(FB, 52), fill=(235, 232, 225), anchor="mm")
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "f.png"
        im.save(p)
        ln = LEN.get(k, 8)
        aud = ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"] if k in LEN else []
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-i", str(p)] + aud + ["-t", str(ln), "-r", "30", "-c:v", "libx264",
                        "-pix_fmt", "yuv420p"] + (["-c:a", "aac", "-shortest"] if aud else ["-an"]) + [str(out)], check=True)
    print("자리표시 →", out)
