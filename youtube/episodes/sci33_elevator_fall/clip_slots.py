"""원음 클립 자리표시 + 실제 컷 기록 (12/18 엘리베이터 편) → assets/foreign_raw/ev_clip1~4.mp4 (1280x720 · 30fps · AAC 48k 스테레오)
실제 컷(CUTS)은 컨테이너가 지워지면 사라짐(assets/foreign_raw는 git 밖) → 드라이브 원본을 받아 `python3 clip_slots.py <원본 폴더>`로 다시 자른다.
  원본 파일 이름에 YouTube ID 포함(예: pZ2A-bPRBGM.mp4) · 원본이 없으면 그 자리는 자리표시(200KB 넘는 진짜 컷은 건드리지 않음)
  드라이브 파일 ID: pZ2A-bPRBGM = 1FXwS5hmVzRKj9oEKxzL7flNeI9vSzmgQ(약 560MB · 49분 풀 에피소드) · nzKCMMkyLow = 1veYsvxnEagl81Fccm-T3zXP2WTlZgo0y
                    OsgFoPn4wC8 = 1kuGDwGHfFWr_8vbyhzDxgtNsSP3DOeO_"""
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
FB = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
SLOTS = {1: ("클립 ① 자리", "미스버스터즈 Elevator of Death 낙하  (youtu.be/pZ2A-bPRBGM)"),
         2: ("클립 ② 자리", "1945 B-25 엠파이어스테이트 충돌 뉴스릴  (youtu.be/nzKCMMkyLow)"),
         3: ("클립 ③ 자리", "미스버스터즈 점프 판정 Busted  (youtu.be/pZ2A-bPRBGM)"),
         4: ("클립 ④ 자리", "1854 오티스 줄 끊기 재연  (youtu.be/OsgFoPn4wC8)")}
# 12/18 실제 컷 (드라이브 원본 · faster-whisper small + medium 받아쓰기 + 프레임 확인) — 번호: (원본 YouTube ID, 시작 초, 길이 초, 화면 처리)
CUTS = {1: ("pZ2A-bPRBGM", 2526.0, 18.0, "scale=1280:720:flags=lanczos"),   # 미스버스터즈 풀 에피소드 42:06~42:24 · 애덤 '5, 4, 3, 2' → 칸 낙하 → 여러 각도 다시 보기
        2: ("nzKCMMkyLow", 16.3, 13.0, "scale=1020:720:flags=lanczos,pad=1280:720:130:0:black"),   # 1945 뉴스릴(영국 영어 내레이션 · YouTube 업로더 indylover2010 2014) 0:16.3~0:29.3 · 0:27.5부터 음악 · 소음 커져 13초로 · 화면 위 Bandicam 글자 박힘 · '시야 거의 0 · 시속 200마일 · 78 · 79층 · 벽 7개' (뒤 0:43 'A lift crashed down 80 floors, killing the occupants'는 당시 오보 → 안 씀)
        3: ("pZ2A-bPRBGM", 2655.5, 21.0, "scale=1280:720:flags=lanczos"),   # 같은 영상 44:15.5~44:36.5 · '시속 53마일로 뛰어오를 수 없다면 죽는다' → 'definitively and finally busted'
        4: ("OsgFoPn4wC8", 56.2, 23.5, "scale=1280:720:flags=lanczos"),   # 'Before the Switch' 해설 영상(2026.11.12 · 영어 내레이션 + 재연 그림 · 영상이 직접 '재연이지 실제 사진 아님'이라 밝힘) 0:56.2~1:19.7 · 판매 시연 · 1854 크리스털 팰리스 · 줄 끊기 · '몇 인치만 떨어지고 멈춤'
        }
LEN = {k: v[2] for k, v in CUTS.items()}


def recut(src_dir):
    """드라이브 원본 폴더(파일 이름에 YouTube ID 포함)에서 CUTS 를 다시 자른다."""
    for k, (vid, ss, dur, vf) in CUTS.items():
        src = next((p for p in sorted(Path(src_dir).iterdir()) if vid in p.name and p.suffix in (".mp4", ".mkv", ".webm", ".mov")), None)
        if src is None:
            print("원본 없음:", vid)
            continue
        out = ROOT / "assets/foreign_raw" / f"ev_clip{k}.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-i", str(src), "-t", str(dur), "-vf", f"{vf},fps=30,format=yuv420p",
                        "-af", f"afade=t=in:d=0.1,afade=t=out:st={dur - 0.2:.2f}:d=0.2,aresample=48000", "-ac", "2",
                        "-c:v", "libx264", "-crf", "20", "-c:a", "aac", "-b:a", "160k", "-map", "0:v:0", "-map", "0:a:0", str(out)], check=True)
        print("실제 컷 →", out)


if len(sys.argv) > 1:
    recut(sys.argv[1])
for k, (a, b) in SLOTS.items():
    out = ROOT / "assets/foreign_raw" / f"ev_clip{k}.mp4"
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
                        "-t", str(LEN.get(k, 12.0)), "-r", "30", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(out)], check=True)
    print("자리표시 →", out)
