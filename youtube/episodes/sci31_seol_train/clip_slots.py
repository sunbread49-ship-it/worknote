"""현장 클립 자리표시 (12/16 설 기차표 편) → assets/media/gs_clip1~5.mp4 (1280x720 · 무음 소리 트랙 · 길이 = LEN)
진짜 클립을 받으면 같은 파일명으로 덮어쓰면 된다(episode.yaml 머리말 '원음 클립' 링크 · 구간 참고). 200KB 넘는 파일(진짜 클립)은 건드리지 않음."""
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
FB = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
SLOTS = {1: ("클립 ① 자리", "KBS 뉴스9 2025.9.17 · 대기번호 100만 번대 화면 + 이용객  (7QghYy-b_OU 약 0:35~0:47)"),
         2: ("클립 ② 자리", "SBS 비디오머그 · 90년대 서울역 광장 밤샘 · 경찰 새치기 단속  (_1NXN6M4g0k 약 3:26~3:42)"),
         3: ("클립 ③ 자리", "MBC 상암비디오 · 용산역 창구 '서서라도 올라가야'  (ewB0Ku8RGrA 약 1:21~1:40)"),
         4: ("클립 ④ 자리", "MBC 상암비디오 · 역 앞 암표상 '표표! 평택 평택!'  (ewB0Ku8RGrA 약 1:43~1:56)"),
         5: ("클립 ⑤ 자리", "광주MBC 2016 · 목포역 새벽 3시 어머니 '딸 때문에'  (3sqxRivRJCM 약 1:08~1:29)")}
LEN = {1: 7.45, 2: 13.5, 3: 20.3, 4: 14.8, 5: 16.4}   # 12/16 드라이브 원본 실제 컷 길이(episode.yaml 머리말 구간)
for k, (a, b) in SLOTS.items():
    out = ROOT / "assets/media" / f"gs_clip{k}.mp4"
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
