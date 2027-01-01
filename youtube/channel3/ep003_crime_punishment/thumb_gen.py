import gen as G, sys
from concurrent.futures import ThreadPoolExecutor
T={"tA":("R","Dramatic YouTube thumbnail background: big close-up portrait of RODION on the RIGHT third of the frame, face large, staring at the viewer with guilty haunted eyes, warm candle light on one side of his face, deep navy on the other. The LEFT two thirds are an empty plain dark navy background with soft glow."),
"tB":("G","Dramatic YouTube thumbnail background: on the RIGHT third, a dark green apartment door open just a crack with the OLD PAWNBROKER WOMAN's suspicious glowing eyes peering out, large; a man's shadow falls on the door. The LEFT two thirds are an empty plain dark wall in warm ochre shadow."),
"tC":("R","Dramatic YouTube thumbnail background: in the far RIGHT third, RODION on his knees in golden dusty daylight, head bowed, both hands on the ground, seen large from the side; faint laughing crowd silhouettes far behind him. The LEFT two thirds are empty plain hazy warm golden sky and dust, no people there.")}
def go(k):
    r,p=T[k]; return G.call(G.D/f"thumb/{k}.png",G.STYLE+"Characters (match references exactly): "+"; ".join(G.CH[c] for c in r)+". Brighter and higher contrast than usual. Scene: "+p,[G.D/f"ref/{c}.png" for c in r],"thumb")
with ThreadPoolExecutor(3) as ex: print(list(ex.map(go,sys.argv[1:] or T)))
