import re,glob,difflib,sys
sys.path.insert(0,'build/verify')
def stems(p):
    s=open(p).read()
    return [re.sub(r'\s+',' ',m)[:300] for m in re.findall(r'\\mcq(?:long)?\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}\{((?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*)\}',s)]
ch={p:stems(p) for p in sorted(glob.glob('chapters/[01]*.tex'))}
mk={p:stems(p) for p in sorted(glob.glob('mocks/mock*.tex'))}
print({p:len(v) for p,v in mk.items()})
allc=[(p,i,t) for p,v in {**ch,**mk}.items() for i,t in enumerate(v,1)]
for p,v in mk.items():
  for i,t in enumerate(v,1):
    if len(t)<40: continue
    for q,j,u in allc:
      if q==p and j==i: continue
      if (q,j)<(p,i) and q in mk: continue
      r=difflib.SequenceMatcher(None,t,u).quick_ratio()
      if r>0.85 and difflib.SequenceMatcher(None,t,u).ratio()>0.85:
        print(f"{p}:{i} ~ {q}:{j}\n  {t[:140]}\n  {u[:140]}")
