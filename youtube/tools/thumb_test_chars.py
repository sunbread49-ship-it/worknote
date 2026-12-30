"""이미지 수집 테스트 썸네일 (12/5 사용자: 소닉 · 아이언맨 · 루피) — 빙 이미지 검색 → 누끼 → 지식채널 스타일"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_seoul as TS  # noqa: E402
from thumb_subway import title  # noqa: E402
from thumb_sci10b import base, finish, RED, PEN  # noqa: E402
from thumb_sci14 import cut  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
f = base()
print(f.size)
f.alpha_composite(cut("tst_iron", 800, rot=-6), (1110, -10))
f.alpha_composite(cut("tst_sonic", 640, rot=4), (850, 440))
f.alpha_composite(cut("tst_luffy", 720, rot=-3), (1420, 380))
f.alpha_composite(TS.text("소닉 vs 아이언맨 vs 루피", PEN, 92, RED), (90, 80))
title(f, "캐릭터 하나로\n번 돈,\n1등은?", (80, 220), 158)
out = ROOT / "out/_img/test_thumb.png"
finish(f).save(out)
print(out)
