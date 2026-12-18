"""원음 클립 자리표시 + 실제 컷 기록 (12/18 최악의 타이밍 편) → assets/foreign_raw/wt_clip1~3.mp4 (1280x720 · 30fps · AAC 48k 스테레오)
실제 컷(CUTS)은 컨테이너가 지워지면 사라짐(assets/foreign_raw는 git 밖) → 드라이브 원본을 받아 `python3 clip_slots.py <원본 폴더>`로 다시 자른다.
  원본 파일 이름에 YouTube ID 포함(예: AVIrUDEw5Gs.mp4) · 원본이 없으면 그 자리는 자리표시(200KB 넘는 진짜 컷은 건드리지 않음)
  드라이브 파일 ID: AVIrUDEw5Gs = 1bUS1Z9eo9jLRaf17K-92rDcc7eypOZgk · jlGVHOd2hdo = 1mNUMnteoma5e3-S3MKaKkgFib2Hu5D9U
                    3u3HNxccxEg = 1EeX1tAjdmWoJuv_IFNqOSZm8z3rJILvB · Tgo4lJkqQaU = 130NNHKcviY1E8zXmW7ZzEY-5Wh7rHf5K
                    HAwptsxebgI = 1V9gyYK7-pWmeWR5YFaenrIQdkvayi8dm (12/18 사용자 업로드 · Charlie Rose 2008.10.1 버핏 인터뷰 54분)
  Q5(2026.11 AI 조정 뉴스)는 12/18 오후에 장면째 뺐다 · Q4 버핏은 Charlie Rose 원본으로 다시 넣음(CUTS 4)."""
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
FB = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
SLOTS = {1: ("클립 ① 자리", "2008.9.15 리먼 직원 상자 · AP  (youtu.be/AVIrUDEw5Gs)"),
         2: ("클립 ② 자리", "1987.10.19 블랙 먼데이 현장  (youtu.be/jlGVHOd2hdo)"),
         3: ("클립 ③ 자리", "2020.3 서킷브레이커 · NYSE 사장 CNBC  (youtu.be/3u3HNxccxEg)"),
         4: ("클립 ④ 자리", "2008.10.1 버핏 · Charlie Rose  (youtu.be/HAwptsxebgI)")}
# ④ 처음 받은 버핏(Tgo4lJkqQaU)은 뺌: 받아 보니 ChewDog Charts 2019.4.29 자사주 매입 해설 영상(내레이터 목소리 + 정지 사진뿐 · 버핏 육성 없음 · 'be fearful…'도 내레이터가 인용) → 장면째 뺌
# 12/18 실제 컷 (드라이브 원본 · faster-whisper small + medium 받아쓰기 + 프레임 확인) — 번호: (원본 YouTube ID, 시작 초, 길이 초, 화면 처리)
CUTS = {1: ("AVIrUDEw5Gs", 53.0, 21.4, "crop=480:360:80:0,scale=960:720:flags=lanczos,pad=1280:720:160:0:black"),  # AP 런던 카나리 워프 리먼 유럽 본사 0:53~1:14.4 · 상자 든 직원 '기분이 어떠세요?' → 신입 '일주일 만에 첫 관문에서 끝'
        2: ("jlGVHOd2hdo", 56.0, 17.4, "scale=960:720:flags=lanczos,pad=1280:720:160:0:black"),  # 1987.10.19 블랙 먼데이 당일 뉴스(Film Archives 기록 영상 · 화면에 타임코드 · 워터마크 박힘) 0:56~1:13.4 · 'bubble bursts' → 'down and down' → 'bloodbath'
        3: ("3u3HNxccxEg", 7.4, 20.5, "scale=1280:720:flags=lanczos"),  # CNBC 2020.3.12 두 번째 서킷브레이커(9:35 정지 · 9:50 재개) 객장 0:07.4~0:27.9 · 밥 피사니 '이렇게 그만 만나야겠네요' → 커닝햄 '15분 멈췄다 다시 엽니다'
        4: ("HAwptsxebgI", 145.0, 15.4, "scale=1280:720:flags=lanczos"),  # 12/18 저녁 Charlie Rose 2008.10.1(샌디에이고 KPBS · GE 30억 달러 투자 발표 날 · 버핏 본인 육성 · 박힌 자막 없음) 2:25.0~2:40.4 · 'greedy when others are fearful … never seen people as fearful' (중간 'And where are they now?'는 찰리 로즈 · 앞 'Yeah,'는 small만 들려 뺌)
        }
LEN = {k: v[2] for k, v in CUTS.items()}


def recut(src_dir):
    """드라이브 원본 폴더(파일 이름에 YouTube ID 포함)에서 CUTS 를 다시 자른다."""
    for k, (vid, ss, dur, vf) in CUTS.items():
        src = next((p for p in sorted(Path(src_dir).iterdir()) if vid in p.name and p.suffix in (".mp4", ".mkv", ".webm", ".mov")), None)
        if src is None:
            print("원본 없음:", vid)
            continue
        out = ROOT / "assets/foreign_raw" / f"wt_clip{k}.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-i", str(src), "-t", str(dur), "-vf", f"{vf},fps=30,format=yuv420p",
                        "-af", f"afade=t=in:d=0.1,afade=t=out:st={dur - 0.2:.2f}:d=0.2,aresample=48000", "-ac", "2",
                        "-c:v", "libx264", "-crf", "20", "-c:a", "aac", "-b:a", "160k", "-map", "0:v:0", "-map", "0:a:0", str(out)], check=True)
        print("실제 컷 →", out)


if len(sys.argv) > 1:
    recut(sys.argv[1])
for k, (a, b) in SLOTS.items():
    out = ROOT / "assets/foreign_raw" / f"wt_clip{k}.mp4"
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
                        "-t", str(LEN.get(k, 15.0)), "-r", "30", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(out)], check=True)
    print("자리표시 →", out)
