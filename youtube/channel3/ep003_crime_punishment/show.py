import json
for r in json.load(open('takes.json')): print(r['g'][0],r['take'],'x',r.get('x'),'HNR',r.get('hnr'),'저음',r.get('low'),'f0',r.get('f0'),'일치',r.get('match'),r.get('tail'),r.get('err',''))
