"""data/dart_<회사>.json → 결산(기말) 배당 표: 결정 공시일 · 배당구분 · 1주당 배당금(보통주) · 배당기준일"""
import json, re, sys
from pathlib import Path
D = Path(__file__).parent / "data"


def rows(name):
    out = []
    for r in json.load(open(D / f"dart_{name}.json")):
        t = re.sub(r"\s*\|\s*", "\n", r.get("text", ""))
        t = re.sub(r"\n+", "\n", t)
        if "배당결정" not in r["title"] and "현물배당결정" not in r["title"]:
            continue
        kind = re.search(r"배당구분\n([^\n]+)", t)
        dps = re.search(r"1주당\s*배당금\s*\(원\)\n\s*보통주식?\n\s*([\d,\.]+)", t)
        yl = re.search(r"시가배당[율률]\s*\(%\)\n\s*보통주식?\n\s*([\d\.]+)", t)
        base = re.search(r"배당기준일\n\s*([\d\-\.]+)", t)
        out.append(dict(rcp=r["rcp"], kind=kind.group(1).strip() if kind else "?", dps=float(dps.group(1).replace(",", "")) if dps else None,
                        base=base.group(1) if base else None, yld=float(yl.group(1)) if yl else None, title=r["title"]))
    return sorted(out, key=lambda x: x["rcp"])


if __name__ == "__main__":
    for n in sys.argv[1:]:
        print("==", n)
        for x in rows(n):
            print(f'  {x["rcp"][:8]} {x["kind"]:6} {x["dps"]} 기준일 {x["base"]}  {x["title"][:24]}')
