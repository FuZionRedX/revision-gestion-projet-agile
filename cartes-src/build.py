import re, json, os, html, random, sys
sys.path.insert(0,'/home/claude'); sys.path.insert(0,'/home/claude/cartes')
import gen, subprocess
_js=open('/home/claude/revision-gestion-projet-agile/index.html',encoding='utf8').read()
_a=_js.index('const COURS=[');_b=_js.index('\n];\nfunction chips',_a)
open('/tmp/cours.js','w',encoding='utf8').write('console.log(JSON.stringify('+_js[_a+len('const COURS='):_b+2]+'))')
C=json.loads(subprocess.check_output(['node','/tmp/cours.js']))
STOP=set("pour dans avec sans plus sont cette ceux elle elles leur leurs être avoir faire fait comme mais donc alors aussi entre chez très tout tous toute toutes quel quelle quels quelles quoi dont mots mot cela ainsi vers sous".split())
def plain(h): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',h)))
TXT=[plain(c[2]) for c in C]
def hl(sec,q,a):
    t=TXT[sec].lower(); best=''
    for src in (a,q):
        w=re.findall(r"[\wÀ-ÿ’'-]+",src)
        for n in (4,3,2,1):
            for i in range(len(w)-n+1):
                g=w[i:i+n]
                if n==1 and (len(g[0])<6 or g[0].lower() in STOP): continue
                if all(x.lower() in STOP or len(x)<3 for x in g): continue
                s=' '.join(g)
                if s.lower() in t and len(s)>len(best): best=s
    # return the exact casing as in text
    if best:
        i=t.find(best.lower()); return TXT[sec][i:i+len(best)]
    return ''
def conv(line):
    k,rest=line[0],line[2:]
    if k=='Q':
        q,a=[x.strip() for x in rest.split('||',1)]; return q,a
    if k=='V':
        q,a=[x.strip() for x in rest.split('||',1)]; return 'Vrai ou faux ? '+q,a
    if k=='T':
        m=re.search(r'\[([^\]]+)\]',rest); a=m.group(1)
        return rest.replace(m.group(0),'[…]')+'  (Complète le mot manquant.)', f'{a} — {rest.replace("[","").replace("]","")}'
    raise ValueError(line)
mod=lambda i:'0' if i<=8 else '2' if i<=13 else '3' if i<=18 else '4' if i<=24 else '5'
out=[];rep=[]
for i in range(31):
    lines=[]
    f=f'n{i:02d}.txt'
    if os.path.exists(f): lines=[l.strip() for l in open(f,encoding='utf8') if l.strip()]
    if i in gen.GEN: lines+=gen.GEN[i](14)
    seen=set();cards=[]
    for l in lines:
        q,a=conv(l)
        if q in seen: continue
        seen.add(q);cards.append((q,a))
    cards=cards[:100]
    nh=0
    for q,a in cards:
        h=hl(i,q,a); nh+=bool(h); out.append([mod(i),q,a,i,h])
    rep.append((i,len(cards),nh))
print(rep)
random.Random(1).shuffle(out)
open('/home/claude/revision-gestion-projet-agile/cartes.js','w',encoding='utf8').write('/* Réserve de flashcards (paquets). Généré. */\nconst RES='+json.dumps(out,ensure_ascii=False,separators=(',',':'))+';\n')
print(len(out))
