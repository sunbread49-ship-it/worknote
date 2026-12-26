"""원음 클립 자리표시 + 실제 컷 기록 (12/19 인텔 −58% 편) → assets/foreign_raw/it_clip1~5.mp4 (1280x720 · 30fps · AAC 48k 스테레오)
실제 컷(CUTS)은 컨테이너가 지워지면 사라짐(assets/foreign_raw는 git 밖) → 드라이브 원본을 받아 `python3 clip_slots.py <원본 폴더>`로 다시 자른다.
  드라이브 폴더 1GxOIW9l9mNO5HW66w19jzTBytVd4D8W5 · 원본 파일 이름 = CUTS 의 YouTube ID
12/19 본 렌더(faster-whisper small 전체 + medium 구간 받아쓰기 + 프레임 확인):
  · 머스크 14A 클립(LvNlwDAfTBA)은 사용자 '볼 수 없음' → 뺌 · 09m 장면에 실사 배경 + 기사 인용 카드로 대신
  · dQKOCxlB0cU 는 받아 보니 2026.10.30 폭락 뉴스가 아니라 Yahoo Finance 2026.1 'Intel plunges on weak Q1 outlook'(4분기 실적 다음 날)
    → 인트로(10/30 폭락) 자리에 못 씀 · 날짜가 맞는 '길 ① 큰 고객'(09 · 09m 사이)으로 옮겨 '투자자는 고객 이름을 기다린다' 구간
  · 인트로 첫 클립(0~15초)은 트럼프 같은 회견 중 '인텔은 세계 최대 칩 회사였다 → 해외(대만)로 나갔다' → 01b '반도체의 왕좌'로 이어짐
  · 정적인 클립(3 어닝콜 · 5 TomorrowX 대담)은 episode.yaml quote 의 bgv(원음 + 실사 배경 + 이름표 · 원본 화면은 처음 1.5초 → 작은 창)"""
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
FB = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
PORTRAIT = ("split[a][b];[a]scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,boxblur=24:2,eq=brightness=-0.18[bg];"
            "[b]scale=-2:720:flags=lanczos[fg];[bg][fg]overlay=(W-w)/2:0")   # 세로 원본(쇼츠형 1080x1920) → 가운데 세로 화면 + 양옆 흐린 같은 화면
# 번호: (원본 YouTube ID, 시작 초, 길이 초, 화면 처리)
CUTS = {1: ("DAniWPTYZUM", 56.85, 12.9, PORTRAIT),   # CNBC-TV18 세로 클립 · 2025.8.22 백악관 트럼프 0:56.85~1:09.75 'Intel was the biggest, most powerful chip company … Taiwan.'
        2: ("DAniWPTYZUM", 102.7, 17.2, PORTRAIT),   # 같은 회견 1:42.7~1:59.9 'I think you should pay us 10% of your company … great deal for them.' (1과 40초 떨어진 다른 구간)
        3: ("Q_jRGB-sWE0", 1033.4, 10.4, "scale=1280:720:flags=lanczos"),   # 인텔 2026 3분기 실적 발표 콜(PreMarket Prep 중계 · 화면 = 장 마감 뒤 INTC 차트 · 숫자) 17:13.4~17:23.8 립부 탄 'In recent weeks, our customers began signaling a PC slowdown based on the memory prices and availability.'
        4: ("dQKOCxlB0cU", 68.2, 10.9, "scale=1280:720:flags=lanczos"),   # Yahoo Finance 'Morning Brief' 2026.1(4분기 실적 다음 날) 1:08.2~1:19.1 'That's the thing the prior CEO bet on … investors are waiting for … who those customers are going to be.'
        5: ("TMGyj5BFHv0", 287.6, 11.8, "scale=1280:720:flags=lanczos")}  # TomorrowX Summit 2026.11.18 립부 탄 4:47.6~4:59.4 '18A volume production · first outside customer'
LEN = {k: v[2] for k, v in CUTS.items()}


def recut(src_dir):
    """드라이브 원본 폴더(파일 이름에 YouTube ID 포함)에서 CUTS 를 다시 자른다."""
    for k, (vid, ss, dur, vf) in CUTS.items():
        src = next((p for p in sorted(Path(src_dir).iterdir()) if vid in p.name and p.suffix in (".mp4", ".mkv", ".webm", ".mov")), None)
        if src is None:
            print("원본 없음:", vid)
            continue
        out = ROOT / "assets/foreign_raw" / f"it_clip{k}.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-i", str(src), "-t", str(dur), "-vf", f"{vf},fps=30,format=yuv420p",
                        "-af", f"afade=t=in:d=0.1,afade=t=out:st={dur - 0.2:.2f}:d=0.2,aresample=48000", "-ac", "2",
                        "-c:v", "libx264", "-crf", "20", "-c:a", "aac", "-b:a", "160k", "-map", "0:v:0", "-map", "0:a:0", str(out)], check=True)
        print("실제 컷 →", out)


if len(sys.argv) > 1:
    recut(sys.argv[1])
for k in CUTS:
    out = ROOT / "assets/foreign_raw" / f"it_clip{k}.mp4"
    if out.exists() and out.stat().st_size > 200_000:
        continue
    im = Image.new("RGB", (1280, 720), (31, 51, 80))
    d = ImageDraw.Draw(im)
    d.rectangle((8, 8, 1271, 711), outline=(194, 49, 59), width=8)
    d.text((640, 290), f"클립 {k} 자리", font=ImageFont.truetype(FB, 104), fill=(234, 241, 235), anchor="mm")
    d.text((640, 440), f"youtu.be/{CUTS[k][0]} · {CUTS[k][1]}초부터", font=ImageFont.truetype(FB, 32), fill=(234, 241, 235), anchor="mm")
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "f.png"
        im.save(p)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-i", str(p), "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                        "-t", str(LEN[k]), "-r", "30", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(out)], check=True)
    print("자리표시 →", out)
