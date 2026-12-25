"""채널 공통 디자인 토큰. 색·폰트·크기를 여기서만 바꾸면 전 영상에 반영된다."""
import os as _os
from functools import lru_cache
from pathlib import Path

from PIL import ImageFont

ROOT = Path(__file__).resolve().parents[1]
FONT_DIR = ROOT / "assets" / "fonts"

W, H = 1920, 1080
FPS = 30

# 다크 네이비 + 골드 포인트. 한국 관례대로 상승=빨강, 하락=파랑.
BG_TOP = (16, 22, 40)
BG_BOT = (7, 10, 20)
PANEL = (24, 32, 56)
FG = (238, 241, 248)
MUTED = (138, 150, 176)
FAINT = (52, 62, 90)
GOLD = (255, 194, 70)
UP = (240, 84, 84)
DOWN = (74, 144, 255)
NEUTRAL = (150, 160, 182)

ON_ACCENT = (16, 20, 32)   # 강조색 알약 위 글자색
THEME = __import__("os").environ.get("CH_THEME", "")
if THEME == "08":   # 2026-11-16 사용자 확정: 08 (흰 #FBFBF9 · 진초록 #01422B · 딥레드 #A3161A) — 요소에만, 바탕은 무채색 어둠
    WHITE08, GREEN08, RED08 = (251, 251, 249), (1, 66, 43), (163, 22, 26)
    GREEN_L, RED_L = (72, 176, 120), (232, 66, 62)   # 어두운 화면 위 글자 · 선용 밝은 톤
    BG_TOP, BG_BOT, PANEL = (22, 24, 24), (8, 9, 9), (32, 36, 35)
    FG, MUTED, FAINT, NEUTRAL = WHITE08, (150, 160, 156), (58, 64, 62), (160, 168, 165)
    GOLD, UP, DOWN = RED_L, GREEN_L, RED_L   # 빨강 = 손해 · 경고 · 핵심 / 초록 = 기준 · 정답 (사용자 11.16)
    ON_ACCENT = WHITE08

WIS = __import__("os").environ.get("HF_WIS") == "1"   # 12/8 wisdom: 상자 없는 자막 · 진행바/챕터 없음
CALM = __import__("os").environ.get("HF_CALM") == "1"   # 12/8 차분한 모드: 무채색 바탕 · 강조색 하나 · 장식 최소
if CALM:
    GOLD = (226, 186, 96)
if WIS:
    GOLD = (245, 197, 66)
SAFE_X = 120          # 좌우 여백
SUB_Y = 1032          # 자막 기준선(하단)
# 12/25 사용자(경쟁 채널 비교): 위즈덤 스타일은 유지하고 자막 · 화면 글자만 '조금씩' 키움 — 새 편부터 (episode.yaml `wis_big: true` → HF_WIS_BIG=1)
#   기본 꺼짐: 이미 올린 편 · 공개 대기 편을 다시 렌더해도 결과가 같아야 함
WIS_BIG = WIS and _os.environ.get("HF_WIS_BIG") == "1"
SUB_FONT = ("ExtraBold", 66) if WIS_BIG else ("Bold", 54)   # 66px = 한글 높이 60px(화면 5.6%) · 예전 54px = 49px(4.5%)
SUB_STROKE = 5 if WIS_BIG else 4
SUB_MAX = 28 if WIS_BIG else 36   # 한 줄 최대 글자 수 · 66px 한글 한 자 57px → 28자(띄어쓰기 없이 한글만이어도) ≈ 1,600px < 1,640px
SUB_MAX_PX = 1640                 # 1줄 원칙: 이보다 넓으면 글자를 줄이지 않고 단어 경계에서 다음 자막으로 (WIS_BIG만)
WIS_SCALE = (1.15, 1.25, 28) if WIS_BIG else None   # 슬라이드 글자 배수: (제목 · 라벨 · 본문, 큰 숫자 120px 이상, 깨알 글씨 최소 px)


@lru_cache(maxsize=None)
def font(weight: str, size: int) -> ImageFont.FreeTypeFont:
    """weight: Regular / Medium / SemiBold / Bold / ExtraBold / Black"""
    if "." not in weight and _os.environ.get("HF_FONT") and _os.environ.get("HF_FONT_SKIP") != "1":   # 12/5: 자막 · 헤더도 슬라이드 폰트로
        weight = _os.environ["HF_FONT"]
    path = FONT_DIR / (weight if "." in weight else f"Pretendard-{weight}.otf")   # 12/5: 파일명을 주면 다른 폰트
    if not path.exists():
        raise SystemExit("폰트가 없습니다. 먼저 `python tools/fetch_assets.py` 를 실행하세요.")
    return ImageFont.truetype(str(path), size)
