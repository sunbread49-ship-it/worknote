"""현장 클립 자리표시 (12/17 패딩 편) → assets/media/pd_clip1~3.mp4 (1280x720 · 무음 소리 트랙 · 길이 = LEN)
진짜 클립을 받으면 같은 파일명으로 덮어쓰면 된다(episode.yaml 머리말 '원음 클립' 링크 · 구간 참고). 200KB 넘는 파일(진짜 클립)은 건드리지 않음."""
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
FB = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
SLOTS = {1: ("클립 ① 자리", "2017.11 평창 롱패딩 밤샘 줄 현장 · 사람 · 표정  (방송 뉴스 · 약 10초)"),
         2: ("클립 ② 자리", "1922 에베레스트 원정 기록 필름 · 트위드 차림 원정대  (BFI 복원 · 약 8초)"),
         3: ("클립 ③ 자리", "필파워 측정 실험 · 통 속 솜털 · 누름판  (약 8초)")}
LEN = {1: 10.0, 2: 8.0, 3: 8.0}   # episode.yaml quote 구간과 같게
for k, (a, b) in SLOTS.items():
    out = ROOT / "assets/media" / f"pd_clip{k}.mp4"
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
