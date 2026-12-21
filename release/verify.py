# SPDX-License-Identifier: MIT
# Copyright (c) 2026 苍南县晶达工艺品有限公司
"""Check the local archive and compute grouped findings. Standard Python 3.10+ only."""
import csv,hashlib,math,statistics as st,itertools as it
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parent
if not __debug__:raise SystemExit('Run without -O')
def rows(table):
    with (ROOT/(table+'.csv')).open(encoding='utf8',newline='') as f:
        return list(csv.DictReader(f))
def total(r,col):return sum(int(x[col]) for x in r)
def verify_files():
    seen=set()
    for line in (ROOT/'SHA256SUMS.txt').read_text(encoding='ascii').splitlines():
        digest,name=line.split('  ',1)
        assert name in FILES and name not in seen
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest,name
        seen.add(name)
    assert seen==set(FILES)
FILES=['LICENSE-MIT.txt', 'README.md', 'fields.csv', 'fit.csv', 'geometry.csv', 'verify.py']
verify_files()
from functools import lru_cache
STOCKS={(787,1092),(850,1168),(880,1230),(889,1194),(1000,1400)}
@lru_cache(maxsize=512)
def frontier(a,b):
    # Alternative dynamic program indexed by the number of pieces, not cut positions.
    # If a child can be replaced by a smaller bounding box it cannot hurt either composition.
    W,H=1000,1400
    cap=W*H//(a*b)
    boxes=[[],sorted({(a,b),(b,a)})]
    sizes=dict.fromkeys(STOCKS,1)
    for k in range(2,cap+1):
        options={}
        for left in range(1,k//2+1):
            for x,y in boxes[left]:
                for u,v in boxes[k-left]:
                    if x+u<=W:
                        t=y if y>=v else v
                        if t<options.get(x+u,H+1):options[x+u]=t
                    if y+v<=H:
                        t=x if x>=u else u
                        if y+v<options.get(t,H+1):options[t]=y+v
        line=[];height=H+1
        for width,h in sorted(options.items()):
            if h<height:
                height=h
                line.append((width,h))
        if not line:break
        boxes.append(line)
        for u,v in sizes:
            if any(x<=u and y<=v for x,y in line):sizes[u,v]=k
    return sizes

def one_split(a,b,W,H):
    # Two grids with different orientations need only try possible ends of one uniform grid.
    def pack(x,y):
        best=0
        for l,r in [(a,b),(b,a)]:
            for columns in range(1,x//l+1):
                best=max(best,columns*(y//r)+((x-columns*l)//r)*(y//l))
        return best
    return max(pack(W,H),pack(H,W))

g=rows('geometry')
assert len(g)==15 and total(g,'cases')==186165
fit=rows('fit')
assert [(int(r['trim_w_mm']),int(r['trim_h_mm']),int(r['guard_mm'])) for r in fit]==[(142,208,1),(143,208,1)]
for r in fit:
    assert int(r['tested'])==64 and 0<=int(r['selected'])<=int(r['tested'])
    assert int(r['fits']) in (0,1) and (int(r['fits']) or int(r['selected'])==0)
    print('Trim, sheet yield, planned selections in 64:',r['trim_w_mm'],r['blanks'],r['selected'])
counts=Counter()
yields={}
for w in range(90,191):
    for h in range(max(w,130),271):
        for c in (0,1,2):
            a,b=w+2*c,h+2*c
            if (a,b) not in yields:yields[a,b]=frontier(a,b)
            for W,H in STOCKS:
                n=yields[a,b][W,H]
                grid=max((W//a)*(H//b),(W//b)*(H//a))
                single=one_split(a,b,W,H)
                assert grid<=single<=n<=W*H//(a*b)
                key=(W,H,c)
                for col,value in [('cases',1),('grid_gain',n>grid),('split_gain',n>single),('area_bound_hit',n==W*H//(a*b))]:
                    counts[key,col]+=value
                for i,j in [(1,0),(0,1)]:
                    if w+i>190 or h+j>270 or w+i>h+j:continue
                    if (a+i,b+j) not in yields:yields[a+i,b+j]=frontier(a+i,b+j)
                    y=yields[a+i,b+j][W,H]
                    assert y<=n
                    counts[key,'comparisons']+=1
                    counts[key,'drops']+=y<n
                    counts[key,'drops10']+=y*10<=n*9
assert {(int(r['stock_w_mm']),int(r['stock_h_mm']),int(r['guard_mm']))for r in g}=={(*s,c)for s in STOCKS for c in range(3)}
for r in g:
    key=tuple(map(int,list(r.values())[:3]))
    for col in list(r)[3:]:assert counts[key,col]==int(r[col]),(key,col)
for r in fit:
    n=yields[int(r['trim_w_mm'])+2,210][889,1194]
    assert n==int(r['blanks'])
    print('Sheets for 48000 leaves without allowances:',math.ceil(48000/n))
print('Distinct geometric problems',len(yields)*5)
for k in list(g[0])[3:]:print(k,total(g,k))

print('Checks passed.')
