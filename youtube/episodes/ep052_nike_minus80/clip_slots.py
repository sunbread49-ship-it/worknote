"""원음 클립 자리표시 + 실제 컷 기록 (12/17 수정 · 조던 축 · 원음 더 길게) → assets/foreign_raw/nk_raw_<이름>.mp4 (1280x720 · 30fps · AAC 48k 스테레오)
사용자가 드라이브로 진짜 영상을 주면 같은 이름으로 잘라 덮어쓰고 episode.yaml 의 start/end · subs 시각을 실제 발언(STT)에 맞춘다.
실제 컷(CUTS)은 컨테이너가 지워지면 사라짐(assets/foreign_raw는 git 밖) → 드라이브 원본을 받아 `python3 clip_slots.py <원본 폴더>`로 다시 자른다.
  드라이브 폴더 1GxOIW9l9mNO5HW66w19jzTBytVd4D8W5 · 원본 파일 이름 = CUTS 의 src (YouTube ID)"""
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
FB = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
RAW = {"q2": ("원음 자리 · 2026.12.17 2분기 실적", "실적 콜 · CNBC 등 보도 · 12/17 발표 뒤 확정 (약 10초)", 10),
       "worst": ("원음 자리 (예비) · 2024.6.28 역대 최악의 하루", "CBS News (B9fv_szgLNk · 앵커 'worst sales day'는 틀린 말 → 쓰면 자막 정확히)", 10)}
# 12/17 실제 컷 (드라이브 원본 · faster-whisper small STT + 프레임 확인) — 이름: (원본 YouTube ID, 시작 초, 길이 초, 화면 처리)
CUTS = {"banned": ("5ctcvIJWFkc", 11.0, 19.7, "scale=960:720:flags=lanczos,pad=1280:720:160:0:black"),   # 1985 'Banned' 광고 · 문장 4개 전부(음악 깔림 없음)
        "hill": ("0ecPv9rHi18", 381.8, 15.2, "scale=1280:720"),        # 힐 Fox Business 2026.6.4 '주가는 따라온다'
        "hill_sport": ("0ecPv9rHi18", 406.6, 10.2, "scale=1280:720"),  # 힐 같은 인터뷰 'Lead with sport … we win'
        # 12/17 ② 드라이브 조던 클립 4개 중 고름(faster-whisper small 전체 받아쓰기 + 프레임 확인)
        "retire93": ("6uupItrCoFc", 873.3, 17.7, "crop=480:360:80:0,scale=960:720:flags=lanczos,pad=1280:720:160:0:black"),  # CNN 1993.10.6 생중계 기자회견 14:33.3~ · 'retired means … I don't believe in never'
        "air": ("Ti23L7xTKVI", 70.8, 11.2, "scale=1280:720:flags=lanczos"),  # 'AIR'(2023) 공식 예고편(국제판 · 화면 글자 없음) 1:10.8~ · 'What's the plan? … Michael Jordan.'
        # 12/17 ③ 드라이브 재업로드 2개(faster-whisper small + medium 받아쓰기 + 프레임 확인)
        "kit26": ("qHGqzdCKjAU", 46.6, 15.7, "scale=1280:720:flags=lanczos"),   # YTN 2026.3.19 리포트 0:46.6~1:02.3 · 보라 원정 유니폼 클로즈업 → 홈/원정 비교 그래픽(화면 아래 한국어 자막 띠 박힘 → 우리 자막 없음)
        "rip": ("sXEMiJCKxLY", 120.0, 12.6, "scale=1280:720:flags=lanczos")}  # 'Rip the Script' 본편 2:00.0~2:12.6 · 음바페 'Check this out.' → 리사 'Can I get your signature?' → 사인(음악 깔림 → 약 12초)
# 안 고른 원본: CBS Chicago Vault mAJjOI2RbrM(1993 지역 뉴스 · 앵커 · 기자 내레이션 사이 조던 발언 토막) · 'Air' 미국판 예고편 FOhhGFCsGrY(같은 내용 · 화면 왼쪽 아래 'ONLY IN THEATERS APRIL 5' 글자 내내)
# 12/17 '지금 아이콘' 자리(사용자: 조던만 넣으면 반쪽 → 요즘 것도) — kit26 = YTN 2026.3.19 대표팀 유니폼 공개 · rip = 나이키 월드컵 광고 'Rip the Script'(리사 · 호날두 · 음바페)
#   예비(자리 없음): YTN [지금이뉴스] '18년 만에 퇴출당한 나이키'(i-3XL4DGw8A · 2026.9 S&P 100 퇴출) — '요즘 누가 나이키 신어요?' 장면(12a) 뒤에 넣을 수 있음
# 안 쓰는 옛 컷(파일만 남음): knight98 = 28B_sZZ6km4 118.2~130.3(필 나이트 1997 다큐) · 옛 hill = Md6QctIVbA4 661.55~676.0(Bloomberg 2026.2)


def recut(src_dir):
    """드라이브 원본 폴더(파일 이름에 YouTube ID 포함)에서 CUTS 를 다시 자른다."""
    for k, (vid, ss, dur, vf) in CUTS.items():
        src = next((p for p in sorted(Path(src_dir).iterdir()) if vid in p.name and p.suffix in (".mp4", ".mkv", ".webm", ".mov")), None)
        if src is None:
            print("원본 없음:", vid)
            continue
        out = ROOT / "assets/foreign_raw" / f"nk_raw_{k}.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-i", str(src), "-t", str(dur), "-vf", f"{vf},fps=30,format=yuv420p",
                        "-af", f"afade=t=in:d=0.1,afade=t=out:st={dur - 0.2:.2f}:d=0.2,aresample=48000", "-ac", "2",
                        "-c:v", "libx264", "-crf", "20", "-c:a", "aac", "-b:a", "160k", "-map", "0:v:0", "-map", "0:a:0", str(out)], check=True)
        print("실제 컷 →", out)


if len(sys.argv) > 1:
    recut(sys.argv[1])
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
