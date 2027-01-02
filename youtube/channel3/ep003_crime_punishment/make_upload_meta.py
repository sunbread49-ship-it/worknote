# 업로드 메타 + captions.srt (timing.json 기준 · 화면 자막과 같은 나누기)
import json,sys,math
from pathlib import Path
D=Path(__file__).resolve().parent; sys.path.insert(0,str(D)); import render as R
W="/home/user/worknote/morning_1206/3채널_죄와벌"; TM=json.load(open(D/"timing.json")); SH={s["id"]:s for s in TM["shots"]}
MIN=round(TM["total"]/60); SC=R.CFG["scenes"]
TITLE=f"죄와 벌 줄거리 · 결말 {MIN}분 정리, 완전범죄였는데 왜 제 발로 자수했을까"
CH=[(f"S{SC[k-1]:03d}",n) for k,n in ((1,"문 앞에 선 청년"),(2,"벽장 같은 방에 사는 법대생"),(3,"지독한 전당포 할머니"),(4,"어머니의 편지"),(5,"무서운 계산"),(6,"그날 저녁"),(8,"벌은 벌써 시작됐다"),(10,"웃는 수사관"),(12,"소냐의 방"),(13,"나방과 촛불"),(14,"고백"),(16,"네거리에서 경찰서까지"),(17,"시베리아"),(19,"왜 제 발로 걸어 들어갔을까"))]
mm=lambda t:f"{int(t)//60}:{int(t)%60:02d}"; chap="\n".join(f"{mm(0 if i==0 else SH[a]['t0']+0.5)} {b}" for i,(a,b) in enumerate(CH))
DESC=f"""『죄와 벌』, 제목은 다 아는데 너무 두꺼워서 포기하셨나요?
증거도 목격자도 없는 완벽한 범죄. 그런데 청년은 얼마 뒤 제 발로 경찰서에 걸어 들어갑니다. 아무도 못 잡는데, 대체 왜일까요?
도스토옙스키의 『죄와 벌』을 첫 장면부터 결말까지, {MIN}분 동안 쉽고 재미있게 들려 드립니다.

📖 챕터
{chap}

📚 원작: 『죄와 벌』(Преступление и наказание) · 표도르 도스토옙스키, 1866

※ 이 영상은 AI 이미지 · AI 음성으로 제작했습니다. 대본은 원작 내용을 바탕으로 새로 썼고, 번역본 문장은 쓰지 않았습니다. 이야기를 쉽게 풀기 위해 일부 인물과 사건은 줄였습니다.

🌙 책 속의 밤 · 매주 수요일 밤 8시, 새 이야기
잠들기 전, 고전 · 역사 · 전쟁 이야기 한 권

#죄와벌 #책속의밤 #고전문학"""
TAGS=["죄와벌","죄와 벌","죄와벌 줄거리","죄와벌 결말","죄와벌 요약","죄와벌 해석","도스토옙스키","라스콜니코프","소냐","러시아 문학","고전 문학","책 요약","책 줄거리","오디오북","책속의밤"]
def ts(t): ms=int(round(t*1000));h,ms=divmod(ms,3600000);m,ms=divmod(ms,60000);s,ms=divmod(ms,1000);return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"
cues=[]
for s in TM["shots"]:
    ss=R.subs(s["t"]);tot=sum(map(len,ss));acc=0;d=s["voice_end"]-s["start"]
    for k,x in enumerate(ss): a=s["start"]+acc/tot*d;acc+=len(x);b=s["start"]+acc/tot*d;cues.append((a,min(b+0.25,s["t1"]-0.03) if k==len(ss)-1 else b,x))
(D/"captions.srt").write_text("".join(f"{i}\n{ts(a)} --> {ts(b)}\n{x}\n\n" for i,(a,b,x) in enumerate(cues,1)),encoding="utf-8")
PL=json.loads((D.parents[1]/"book_playlists.json").read_text())["고전 문학"]
PIN=f"""🌙 이 이야기가 좋았다면, 이 밤도 들어 보세요
▶ 『어린 왕자』 여섯 살 꼬마의 그림을 어른들은 아무도 알아보지 못했습니다 https://youtu.be/lcez9HJpNKE
📚 고전 문학 모아 듣기 https://www.youtube.com/playlist?list={PL}
매주 수요일 밤 8시, 책 속의 밤"""
json.dump({"channel":"book","title":TITLE,"description":DESC,"tags":TAGS,"category":27,"language":"ko","file":f"{W}/죄와벌_본편_v3.mp4","thumbnail":f"{W}/썸네일_A.jpg","thumbnail_tests":[f"{W}/썸네일_B.jpg",f"{W}/썸네일_C.jpg"],"captions":"captions.srt","publish_at":"2027-01-06T19:50:00+09:00","playlist":"고전 문학","made_for_kids":False,"synthetic_media":True,"pinned_comment":PIN,"duration":round(TM["total"],1),"chapters":chap.splitlines()},open(D/"upload_meta.json","w"),ensure_ascii=False,indent=1)
print(len(TITLE),len(DESC),len(cues));print(chap)
