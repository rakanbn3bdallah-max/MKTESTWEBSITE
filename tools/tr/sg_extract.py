import re,html,json,sys
sys.path.insert(0,'/home/claude/tr'); from norm import key
s=open('bbox.html').read()
pages=re.findall(r'<page width="([\d.]+)" height="([\d.]+)">(.*?)</page>',s,re.S)
out=[];units=[];uidx={}
SPL=re.compile(r'[—–_/…→←↔×·]')
for W,H,p in pages:
    W=float(W);H=float(H);ws=[];us=[]
    for b in re.findall(r'<block[^>]*>(.*?)</block>',p,re.S):
        bw=[(float(a),float(c),float(d),float(e),html.unescape(t)) for a,c,d,e,t in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>',b)]
        if not bw: continue
        txt=' '.join(w[4] for w in bw)
        txt=re.sub(r'\s+',' ',txt).strip()
        if txt not in uidx: uidx[txt]=len(units); units.append(txt)
        u=uidx[txt]
        for x0,y0,x1,y1,t in bw:
            parts=[q for q in SPL.split(t)]
            if len(parts)>1:
                n=len(t); pos=0
                for q in SPL.split(t):
                    a=t.find(q,pos) if q else pos
                    if q:
                        qx0=x0+(x1-x0)*a/n; qx1=x0+(x1-x0)*(a+len(q))/n
                        ws.append([qx0,y0,qx1,y1,q,u])
                    pos=a+len(q)+1
            else: ws.append([x0,y0,x1,y1,t,u])
    ws=[[round(a/W*1000),round(b/H*1000),round(c/W*1000),round(d/H*1000),t,u] for a,b,c,d,t,u in ws if key(t)]
    out.append(ws)
json.dump({'pages':out,'units':units},open('sg_words.json','w'),ensure_ascii=False)
d=set()
import glob
for f in glob.glob('/home/claude/tr/dict/*.tsv'):
    for l in open(f): d.add(l.split('|')[0])
ks=sorted({key(w[4]) for pg in out for w in pg}-d)
open('miss.txt','w').write('\n'.join(ks)+'\n')
print(len(units),sum(len(u) for u in units),'missing keys',len(ks),'boxes',sum(len(p) for p in out))
