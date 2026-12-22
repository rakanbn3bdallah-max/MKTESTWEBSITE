import json,glob,sys,os,re
sys.path.insert(0,'/home/claude/tr')
from norm import key
TR='/home/claude/tr'; SITE='/home/claude/mktestwebsite/site'
def load(f,p):
    s=open(f,encoding='utf-8').read().strip(); return json.loads(s[len(p):].rstrip(';'))
D=load(SITE+'/data.js','window.MKT_DATA = '); S=load(SITE+'/sultan.js','window.MKT_SULTAN = ')
d={}
for f in sorted(glob.glob(TR+'/dict/d*.tsv')):
    for ln in open(f,encoding='utf-8'):
        p=ln.rstrip('\n').split('|')
        if len(p)==6 and p[1]!='×': d[p[0]]=[p[1],p[2],p[3],p[4],p[5]]
units=json.load(open(TR+'/units.json')); uid={t:i for i,t in enumerate(units)}
ar={}
for f in sorted(glob.glob(TR+'/ut/t*.txt')):
    for ln in open(f,encoding='utf-8'):
        i,_,a=ln.rstrip('\n').partition('\t')
        if i.strip(): ar[int(i)]=a
W=json.load(open(TR+'/final_words.json'))
os.makedirs(SITE+'/tr',exist_ok=True)
imgs={}
for c in D['chapters']: imgs['p%d'%c['id']]=([s['img'] for s in c['slides']],c['title'],c['id'])
for c in S['decks']: imgs['ds%d'%c['id']]=([s['img'] for s in c['slides']],c['title'],c['id'])
used=set(); index=[]; nbox=0; drop=0
for deck,slides in W.items():
    im,title,cid=imgs[deck]; assert len(im)==len(slides),deck
    U={}; out=[]
    for k,s in enumerate(slides):
        ws=[]
        for w in s['w']:
            x0,y0,x1,y1,tok,un=w[:6]; kk=key(tok)
            if kk not in d: drop+=1; continue
            g=uid.get(s['u'][un]) if un is not None and un<len(s['u']) else None
            if g is not None: U[g]=[units[g],ar.get(g,'')]
            used.add(kk); nbox+=1
            ws.append([x0,y0,x1,y1,tok,kk,g if g is not None else -1])
        out.append({'img':im[k],'w':ws})
    json.dump({'id':deck,'title':title,'slides':out,'u':{str(a):b for a,b in U.items()}},open(SITE+'/tr/%s.json'%deck,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
    index.append({'id':deck,'ch':cid,'kind':'pearson' if deck[0]=='p' else 'sultan','title':title,'n':len(out)})
json.dump({k:d[k] for k in sorted(used)},open(SITE+'/tr/dict.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
index.sort(key=lambda x:(x['ch'],x['kind']))
json.dump(index,open(SITE+'/tr/index.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print('boxes',nbox,'dropped',drop,'dictkeys',len(used))

# ---- final study guide (deck id "sg") ----
G=json.load(open('/home/claude/sg/sg_words.json'))
gar=dict(ar)  # slide translations keyed by slide-unit index; remap by text below
bytext={units[i]:a for i,a in ar.items()}
for f in sorted(glob.glob('/home/claude/sg/ut/g*.txt')):
    for ln in open(f,encoding='utf-8'):
        i,_,a=ln.rstrip('\n').partition('\t')
        if i.strip(): bytext[G['units'][int(i)]]=a
gu={}; gout=[]; gused=set(); gdrop=0
for k,ws in enumerate(G['pages']):
    out2=[]
    for x0,y0,x1,y1,tok,un in ws:
        kk=key(tok)
        if kk not in d: gdrop+=1; continue
        gused.add(kk)
        gu[un]=[G['units'][un],bytext.get(G['units'][un],'')]
        out2.append([x0,y0,x1,y1,tok,kk,un])
    gout.append({'img':'guide/%02d.jpg'%(k+1),'w':out2})
json.dump({'id':'sg','title':'MKT301 Final Study Guide (Ch 2, 3, 6, 7, 9, 14)','slides':gout,'u':{str(a):b for a,b in gu.items()}},open(SITE+'/tr/sg.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
allk=used|gused
json.dump({k:d[k] for k in sorted(allk)},open(SITE+'/tr/dict.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
index.insert(0,{'id':'sg','ch':0,'kind':'guide','title':'MKT301 Final Study Guide','n':len(gout)})
json.dump(index,open(SITE+'/tr/index.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print('guide boxes',sum(len(p['w']) for p in gout),'dropped',gdrop,'missing translations',sum(1 for v in gu.values() if not v[1]))
