import tts as T,json
from concurrent.futures import ProcessPoolExecutor
ST={"F1":"아주 빠른 말속도로 읽어 줘. 친한 친구에게 흥미진진한 사건을 숨 가쁘게 들려주는 이야기꾼처럼, 문장 사이를 거의 쉬지 말고 바로바로 이어서. 낮고 편안한 목소리로 톤은 일정하게, 발음은 또렷하게. 소리치지 말고, 대사는 말투만 살짝 살려 줘. 대본에 없는 말을 덧붙이지 마.",
"F2":"다음 대본을 1.3배속처럼 빠르고 경쾌하게 읽어 줘. 말이 빠른 이야기꾼이 낮은 목소리로 신나게 썰을 풀듯이, 쉼은 아주 짧게, 늘어지는 음절 없이. 목소리 높이는 처음부터 끝까지 비슷하게. 대본에 없는 말을 덧붙이지 마."}
def go(a):
    k,g,t=a; T.C["style"]=ST[k]; T.RAWSTYLE=True; r=T.take((T.G[g],t)); r["st"]=k; return r
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex:
        R=list(ex.map(go,[(k,g,0) for k in ST for g in (0,5)]))
    for r in R: print(r.get("err") or (r["st"],r["g"][0],r["x"],r["match"],r["f0"],r["q"],r["hf"],r["tail"]))
    json.dump(R,open("style_test.json","w"),ensure_ascii=False)
