"""Checks the world grid of WORLD_MAP_V1_TH.md (ChatGPT handoff 2026-11-28): positions vs the grid, every exit points at the
grid neighbour on that side, exits both ways, reachability from the towns, farms reachable without dungeons / bosses,
entrances per dungeon / boss, links whose levels jump 20+, the maps next to each town.
usage: python3 tools/world/check_v1.py [WORLD_MAP_V1_TH.md] [--json OUT.json]"""
import re,sys,collections,json
_a=[a for i,a in enumerate(sys.argv[1:],1) if not a.startswith("--") and sys.argv[i-1]!="--json"]
src=open(_a[0] if _a else "WORLD_MAP_V1_TH.md",encoding='utf-8').read()
# grid
g=src.split('```text')[1].split('```')[0].strip().splitlines()
cols=g[0].split(); pos={}
for line in g[1:]:
    p=line.split(); r=int(p[0])
    for c,v in zip(cols,p[1:]):
        if v!='.': pos[v]=(cols.index(c),r)
print('cells',len(pos))
# tables
rows={}
for line in src.splitlines():
    m=re.match(r'\|\s*(T?\d+[A-FX]|T\d)\s*\|',line)
    if not m: continue
    c=[x.strip() for x in line.strip().strip('|').split('|')]
    if c[0].startswith('T') and len(c)==6: code,coord,N,E,S,W=c; name='';lv=''
    elif len(c)==8: code,name,coord,lv,N,E,S,W=c
    else: continue
    rows[code]=dict(name=name,coord=coord,lv=lv,N=N,E=E,S=S,W=W)
print('rows',len(rows))
D={'N':(0,-1),'S':(0,1),'E':(1,0),'W':(-1,0)};OPP={'N':'S','S':'N','E':'W','W':'E'}
at={v:k for k,v in pos.items()}
issues=[]
for k,r in rows.items():
    x,y=pos[k]; cc=r['coord']
    if cc!='%s%d'%(cols[x],y): issues.append(('coord',k,cc,'%s%d'%(cols[x],y)))
    for d,(dx,dy) in D.items():
        t=r[d]
        if t in ('—','-',''): continue
        nb=at.get((x+dx,y+dy))
        if nb!=t: issues.append(('notneighbour',k,d,t,nb))
        if t in rows and rows[t][OPP[d]]!=k: issues.append(('oneway',k,d,t,rows[t][OPP[d]]))
print('issues',issues)
adj=collections.defaultdict(set)
for k,r in rows.items():
    for d in D:
        t=r[d]
        if t in rows: adj[k].add(t); adj[t].add(k)
# unlinked neighbours
unl=[]
for k,(x,y) in pos.items():
    for d,(dx,dy) in D.items():
        nb=at.get((x+dx,y+dy))
        if nb and nb not in adj[k] and k<nb: unl.append((k,d,nb))
print('grid neighbours with no exit',len(unl)); print(unl)
towns=[k for k in rows if k.startswith('T')]
def bfs(srcs,block=set()):
    dist={s:0 for s in srcs};q=list(srcs)
    while q:
        a=q.pop(0)
        for b in adj[a]:
            if b not in dist and b not in block: dist[b]=dist[a]+1;q.append(b)
    return dist
d=bfs(towns)
print('unreachable',[k for k in rows if k not in d])
farm=[k for k in rows if re.match(r'\d+[A-E]$',k)]
print('farm dist max',max(d.get(k,99) for k in farm), sorted(((d.get(k,99),k) for k in farm),reverse=True)[:8])
# farm graph without F and X: connected?
blk={k for k in rows if k.endswith(('F','X'))}
d2=bfs(towns,blk)
print('farms needing dungeon/boss to reach',[k for k in farm if k not in d2])
# entrances
for k in sorted(blk): print(k,'entrances',sorted(adj[k]))
# level jumps across links
def lv(k):
    s=rows[k]['lv']
    if not s: return None
    a=[int(x) for x in re.findall(r'\d+',s)]; return (a[0],a[-1])
jumps=[]
for a in rows:
    for b in adj[a]:
        if a<b and lv(a) and lv(b):
            j=abs(lv(a)[0]-lv(b)[0])
            if j>=20: jumps.append((j,a,rows[a]['lv'],b,rows[b]['lv']))
print('jumps>=20'); [print(x) for x in sorted(jumps,reverse=True)]
# town neighbourhoods
for t in towns: print(t,{b:rows[b]['lv'] for b in sorted(adj[t])})
if "--json" in sys.argv: json.dump({"pos":pos,"rows":rows},open(sys.argv[sys.argv.index("--json")+1],"w"),ensure_ascii=False)
