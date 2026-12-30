"""EP045 배당락 백테스트용 · DART(거래소 공시) '현금ㆍ현물배당결정' 원문에서 1주당 배당금 · 배당기준일 추출
  python3 episodes/ep045_dividend_exday/dart_div.py 기업은행 [더...]  → data/dart_<회사>.json
"""
import re, sys, json, html, time, urllib.request, urllib.parse
from pathlib import Path

UA = {"User-Agent": "Mozilla/5.0"}
D = Path(__file__).parent / "data"


def get(url, data=None, tries=5):
    for k in range(tries):
        try:
            req = urllib.request.Request(url, data=urllib.parse.urlencode(data).encode() if data else None, headers=UA)
            raw = urllib.request.urlopen(req, timeout=40).read()
            try:
                return raw.decode("utf-8")
            except UnicodeDecodeError:
                return raw.decode("cp949", "ignore")
        except Exception as e:
            time.sleep(2 + 3 * k)
    raise RuntimeError(url)


def listing(name, start, end):
    out, page = [], 1
    while True:
        h = get("https://dart.fss.or.kr/dsab007/detailSearch.ax", {"textCrpNm": name, "startDate": start, "endDate": end, "publicType": "I001", "maxResults": 100, "currentPage": page})
        r = re.findall(r"openReportViewer\('(\d+)'.*?title=\"([^\"]*)\"", h, re.S)
        out += r
        if len(r) < 100:
            return out
        page += 1


def doc_text(rcp):
    m = get(f"https://dart.fss.or.kr/dsaf001/main.do?rcpNo={rcp}")
    p = re.search(r"viewDoc\(\"(\d+)\",\s*\"(\d+)\",\s*\"([^\"]*)\",\s*\"([^\"]*)\",\s*\"([^\"]*)\",\s*\"([^\"]*)\"", m)
    if p:
        q = dict(zip(("rcpNo", "dcmNo", "eleId", "offset", "length", "dtd"), p.groups()))
    else:
        q = dict(re.findall(r"\['(rcpNo|dcmNo|eleId|offset|length|dtd)'\] = \"([^\"]*)\"", m))
    v = get("https://dart.fss.or.kr/report/viewer.do?" + urllib.parse.urlencode(q))
    v = re.sub(r"<(script|style).*?</\1>", "", v, flags=re.S)
    v = re.sub(r"</t[dh]>", " | ", v); v = re.sub(r"</tr>|<br\s*/?>|</p>", "\n", v)
    t = re.sub(r"[ \t\xa0]+", " ", html.unescape(re.sub(r"<[^>]+>", "", v)))
    return re.sub(r"\s*\n[\s|]*\n\s*", "\n", t[t.find("1."):] if "1." in t else t)


if __name__ == "__main__":
    D.mkdir(exist_ok=True)
    for name in sys.argv[1:]:
        rows = []
        for a, b in (("20140101", "20181231"), ("20190101", "20221231"), ("20230101", "20261209")):
            for rcp, t in listing(name, a, b):
                if "배당" in t and ("결정" in t or "기준일" in t or "안내" in t):
                    try:
                        rows.append({"rcp": rcp, "title": t.replace(" 공시뷰어 새창", ""), "text": doc_text(rcp)[:4000]})
                    except Exception as e:
                        rows.append({"rcp": rcp, "title": t, "err": str(e)})
                    time.sleep(0.4)
        (D / f"dart_{name}.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1))
        print(name, len(rows))
