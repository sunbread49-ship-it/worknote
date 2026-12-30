"""검색어 자동완성 모으기 (12/8 사용자: 사람들이 유튜브 · 네이버 · 구글에서 뭘 검색하는지 보고 제목 · 썸네일 연계)
  python3 tools/search_suggest.py 유성우 "쌍둥이자리 유성우" ...   (+ 'ㄱ~ㅎ' 접미 확장: --deep)
사용자 정보는 보내지 않음(일반 UA · 검색어만)."""
import json, sys, urllib.parse, urllib.request

UA = {"User-Agent": "Mozilla/5.0"}


def _get(u):
    try:
        return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=15).read().decode("utf-8", "ignore")
    except Exception as e:  # noqa: BLE001
        return f"ERR {e}"


def yt(q):
    r = _get("https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&hl=ko&gl=kr&q=" + urllib.parse.quote(q))
    try: return json.loads(r)[1]
    except Exception: return []


def google(q):
    r = _get("https://suggestqueries.google.com/complete/search?client=firefox&hl=ko&gl=kr&q=" + urllib.parse.quote(q))
    try: return json.loads(r)[1]
    except Exception: return []


def naver(q):
    r = _get("https://ac.search.naver.com/nx/ac?con=1&frm=nv&ans=2&r_format=json&r_enc=UTF-8&r_unicode=0&t_koreng=1&run=2&rev=4&q_enc=UTF-8&st=100&q="
             + urllib.parse.quote(q))
    try: return [i[0] for i in json.loads(r)["items"][0]]
    except Exception: return []


if __name__ == "__main__":
    deep = "--deep" in sys.argv
    for q in [a for a in sys.argv[1:] if not a.startswith("--")]:
        qs = [q] + ([q + " " + c for c in "ㄱㄴㄷㅁㅂㅅㅇㅈㅊㅎ"] if deep else [])
        for name, fn in (("유튜브", yt), ("구글", google), ("네이버", naver)):
            seen = []
            for x in qs:
                for s in fn(x):
                    if s not in seen: seen.append(s)
            print(f"[{name}] {q}: " + " | ".join(seen[:25]))
