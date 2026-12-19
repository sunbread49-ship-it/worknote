"""원음 클립 자리표시 + 실제 컷 기록 (12/19 삼성 국수 가게 편) → assets/foreign_raw/sg_clip1 · 2 · 3 · 5.mp4 (1280x720 · 30fps · AAC 48k 스테레오)
실제 컷(CUTS)은 컨테이너가 지워지면 사라짐(assets/foreign_raw는 git 밖) → 드라이브 원본을 받아 `python3 clip_slots.py <원본 폴더>`로 다시 자른다.
  드라이브 폴더 1GxOIW9l9mNO5HW66w19jzTBytVd4D8W5 · 원본 파일 이름 = CUTS 의 YouTube ID
12/19 본 렌더(faster-whisper small 전체 + medium 구간 받아쓰기 + 프레임 확인):
  · Rzy8av2dP4c '삼성전자 107조 실적에도 빠진 주가'는 받아 보니 뉴스가 아니라 두 진행자 해설(AI 팟캐스트형 음성 + 슬라이드) → 뺌
    → 대신 KBS 같은 리포트 뒷부분 '완제품 첫 적자 2분기째'(3번 · 10 장면 사이)
  · 휴머노이드(lwW4ACTg0js)는 서울경제TV 앵커 리포트 · 화면의 로봇 그림이 AI 생성 이미지 → 원본 화면은 처음 1.2초만, 나머지는 실사 로봇 배경(bgv)
  · 4번(머스크 YTN)은 v2에서 이미 뺌(파일 sg_clip4 안 씀)"""
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
FB = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
# 번호: (원본 YouTube ID, [(시작 초, 길이 초), …], 화면 처리) — 구간이 둘 이상이면 0.25초 검은 화면 · 무음으로 이어 붙임(편집 표시)
CUTS = {1: ("HbO3BnCX10Y", [(0.0, 15.2)], "scale=1280:720:flags=lanczos"),     # KBS 뉴스12 2026.10.8 앵커 첫 문장 '107조 … 분기 영업이익 100조 시대 … 내년까지 이어질 거라는 전망'
        2: ("Eyt_qTQT8HY", [(61.5, 6.0), (175.4, 13.0)], "scale=1280:720:flags=lanczos"),   # 이건희 육성(자유지성 편집본 · 한국어 자막 박힘 → 우리 자막 없음) 1:01.5 '바꾸려면 철저히 바꿔 … 마누라 자식 빼고 다 바꿔 봐' + 2:55.4 '양을 없애버리고 질을 향해라 … 이게 현실이다'
        3: ("HbO3BnCX10Y", [(105.4, 10.5)], "scale=1280:720:flags=lanczos"),   # 같은 KBS 리포트 1:45.4~1:55.9 '반도체 값 상승으로 완제품 부문 부담 … 첫 적자가 2분기째'
        5: ("lwW4ACTg0js", [(89.7, 8.6)], "scale=1280:720:flags=lanczos")}   # 서울경제TV 2026.12.4 앵커 리포트 1:29.7~1:38.3 '갤럭시 폴더블 폰의 정밀 힌지 기술을 응용해서 섬세한 손동작을 구현한 삼성전자의 첫 휴머노이드 로봇과…' (정적 → 8.6초만)
LEN = {k: sum(d for _, d in v[1]) + 0.25 * (len(v[1]) - 1) for k, v in CUTS.items()}


def recut(src_dir):
    """드라이브 원본 폴더(파일 이름에 YouTube ID 포함)에서 CUTS 를 다시 자른다."""
    for k, (vid, segs, vf) in CUTS.items():
        src = next((p for p in sorted(Path(src_dir).iterdir()) if vid in p.name and p.suffix in (".mp4", ".mkv", ".webm", ".mov")), None)
        if src is None:
            print("원본 없음:", vid)
            continue
        out = ROOT / "assets/foreign_raw" / f"sg_clip{k}.mp4"
        fc, cat = "", ""
        for i, (ss, dur) in enumerate(segs):
            fc += (f"[0:v]trim={ss}:{ss + dur},setpts=PTS-STARTPTS,{vf},fps=30,format=yuv420p[v{i}];"
                   f"[0:a]atrim={ss}:{ss + dur},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,"
                   f"afade=t=in:d=0.1,afade=t=out:st={dur - 0.2:.2f}:d=0.2[a{i}];")
            cat += f"[v{i}][a{i}]"
            if i < len(segs) - 1:
                fc += (f"color=black:s=1280x720:r=30:d=0.25,format=yuv420p[g{i}];"
                       f"anullsrc=r=48000:cl=stereo,atrim=0:0.25[s{i}];")
                cat += f"[g{i}][s{i}]"
        n = len(segs) * 2 - 1
        fc += f"{cat}concat=n={n}:v=1:a=1[v][a]"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-filter_complex", fc, "-map", "[v]", "-map", "[a]",
                        "-c:v", "libx264", "-crf", "20", "-c:a", "aac", "-b:a", "160k", str(out)], check=True)
        print("실제 컷 →", out)


if len(sys.argv) > 1:
    recut(sys.argv[1])
for k in CUTS:
    out = ROOT / "assets/foreign_raw" / f"sg_clip{k}.mp4"
    if out.exists() and out.stat().st_size > 200_000:
        continue
    im = Image.new("RGB", (1280, 720), (43, 36, 32))
    d = ImageDraw.Draw(im)
    d.rectangle((8, 8, 1271, 711), outline=(200, 53, 43), width=8)
    d.text((640, 290), f"클립 {k} 자리", font=ImageFont.truetype(FB, 104), fill=(243, 235, 218), anchor="mm")
    d.text((640, 440), f"youtu.be/{CUTS[k][0]}", font=ImageFont.truetype(FB, 32), fill=(243, 235, 218), anchor="mm")
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "f.png"
        im.save(p)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-i", str(p), "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                        "-t", str(LEN[k]), "-r", "30", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(out)], check=True)
    print("자리표시 →", out)
