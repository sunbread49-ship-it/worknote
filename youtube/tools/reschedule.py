"""예약된 편(롱폼 + 전용 쇼츠)의 공개 시각을 며칠씩 옮긴다 (12/20 사용자: 주식 월 · 목 · 토 · 토요일 자리를 하나씩 당기기)
  python3 tools/reschedule.py --dry      → 계획만 출력
  python3 tools/reschedule.py            → publish_queue.json 시각 변경 + YouTube publishAt(있는 영상만) 변경 + uploads.json publish_at 갱신
비공개(private)가 아닌 영상은 건드리지 않고 중단. 큐 항목 note 의 ep 이름으로 묶어 같은 일수만큼 옮긴다.
"""
import datetime as dt
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import upload as U  # noqa: E402

KST = dt.timezone(dt.timedelta(hours=9))
# ep → (옛 롱폼 날짜, 새 롱폼 날짜) · 주식 채널 (12/20 확정)
MOVES_STOCK = {
    "ep052_nike_minus80": ("2027-01-14", "2026-12-20"),
    "ep046_sector_first_last": ("2026-12-28", "2026-12-26"),
    "ep048_wallst_forecast_nasdaq": ("2026-12-31", "2026-12-28"),
    "ep049_newyear_first_week": ("2027-01-04", "2026-12-31"),
    "ep050_oracle_minus70": ("2027-01-07", "2027-01-02"),
    "ep051_netflix_minus50": ("2027-01-11", "2027-01-04"),
    "ep053_bigtech7_crash": ("2027-01-18", "2027-01-07"),
    "ep054_worst_timing": ("2027-01-21", "2027-01-09"),
    "ep055_intel_minus58": ("2027-01-25", "2027-01-11"),
    "ep056_novo_minus74": ("2027-01-28", "2027-01-14"),
}
# 12/25 사용자: 지식 = 화 · 목 · 토 → 월요일 편을 화요일로 하루씩
MOVES_SCIENCE = {
    "sci25_static_spark": ("2026-12-28", "2026-12-29"),
    "sci27_lost_newyear": ("2027-01-04", "2027-01-05"),
    "sci29_travel_ban": ("2027-01-11", "2027-01-12"),
    "sci32_padding_air": ("2027-01-18", "2027-01-19"),
    "sci34_samsung_noodle": ("2027-01-25", "2027-01-26"),
}
CH = "science" if "--science" in sys.argv else "stock"
MOVES = MOVES_SCIENCE if CH == "science" else MOVES_STOCK
TAG = "12/25 지식 화목토" if CH == "science" else "주식 월목토"
# 12/28 사용자: 주식도 화 · 목 · 토(지식과 같은 요일 · 같은 시각) → 12/28 이후 월요일 편만 화요일로 하루씩
MOVES_STOCK_1228 = {
    "ep048_wallst_forecast_nasdaq": ("2026-12-28", "2026-12-29"),
    "ep051_netflix_minus50": ("2027-01-04", "2027-01-05"),
    "ep055_intel_minus58": ("2027-01-11", "2027-01-12"),
}
# 12/28 사용자: QLD ↔ 넷플릭스 자리 바꿈 → 넷플릭스 1/5 → 1/16(토), QLD는 1/5(화)에 새로 제작
MOVES_STOCK_SWAP = {"ep051_netflix_minus50": ("2027-01-05", "2027-01-16")}
if "--swap0105" in sys.argv:
    CH, MOVES, TAG = "stock", MOVES_STOCK_SWAP, "12/28 QLD와 자리 바꿈"
if "--1228" in sys.argv:
    CH, MOVES, TAG = "stock", MOVES_STOCK_1228, "12/28 주식 화목토"
if CH == "science":
    U.CHANNEL = "SCIENCE"


def main(dry):
    q = json.loads((ROOT / "publish_queue.json").read_text())
    up = json.loads((ROOT / "uploads.json").read_text())
    plan = []
    for e in q:
        if e.get("done") or e["channel"] != CH or e["at"] >= "2099":
            continue
        ep = (e.get("note") or "").split(" ")[0]
        if ep not in MOVES:
            continue
        o, n = (dt.date.fromisoformat(x) for x in MOVES[ep])
        old = dt.datetime.fromisoformat(e["at"])
        new = old + (n - o)
        plan.append((e, ep, old, new))
    for e, ep, old, new in plan:
        print(f"{ep:32s} {e['id']}  {old:%m/%d %H:%M} → {new:%m/%d %H:%M}  {e.get('note','')[len(ep):].strip()}")
    if dry:
        return
    now = dt.datetime.now(KST).replace(tzinfo=None)
    assert all(new > now + dt.timedelta(minutes=20) for *_, new in plan), "새 시각이 너무 가까운 항목이 있음"
    tok = U.access_token()
    for e, ep, old, new in plan:
        st = U.call("GET", f"{U.API}/youtube/v3/videos?part=status&id={e['id']}", tok)["items"][0]["status"]
        if st.get("privacyStatus") != "private":
            raise SystemExit(f"{e['id']} 이(가) 비공개가 아님({st.get('privacyStatus')}) → 중단")
        if st.get("publishAt"):
            body = {k: st[k] for k in ("privacyStatus", "embeddable", "license", "publicStatsViewable", "selfDeclaredMadeForKids", "containsSyntheticMedia") if k in st}
            body["publishAt"] = new.replace(tzinfo=KST).astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
            U.call("PUT", f"{U.API}/youtube/v3/videos?part=status", tok, {"id": e["id"], "status": body})
            chk = U.call("GET", f"{U.API}/youtube/v3/videos?part=status&id={e['id']}", tok)["items"][0]["status"].get("publishAt")
            print("  publishAt", e["id"], chk)
        e["at"] = new.strftime("%Y-%m-%dT%H:%M")
        e["note"] = (e.get("note") or "") + f" · {old:%m/%d}→{new:%m/%d}({TAG})"
    q.sort(key=lambda x: x["at"])
    (ROOT / "publish_queue.json").write_text(json.dumps(q, ensure_ascii=False, indent=1) + "\n")
    # uploads.json publish_at(있으면) 같이 갱신
    moved = {e["id"]: new for e, ep, old, new in plan}

    def walk(o):
        if isinstance(o, dict):
            vid = o.get("id") or o.get("video_id")
            if vid in moved and "publish_at" in o:
                o["publish_at"] = moved[vid].strftime("%Y-%m-%dT%H:%M")
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    walk(up)
    (ROOT / "uploads.json").write_text(json.dumps(up, ensure_ascii=False, indent=2) + "\n")
    print("완료", len(plan))


if __name__ == "__main__":
    main("--dry" in sys.argv)
