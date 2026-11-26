import re,glob,difflib,json
exec(open('build/verify/dedupe.py').read().split("ch={")[0])
def norm(t):
    t=re.sub(r'\\[,;!: ]|\\quad|\\text\{[^}]*\}|\\dfrac|\\frac|\\displaystyle|\\left|\\right|[\s${}]','',t)
    t=re.sub(r'(equals|is|=)$','',t); return t.lower()
ch={p:stems(p) for p in sorted(glob.glob('chapters/[01]*.tex'))}
mk={p:stems(p) for p in sorted(glob.glob('mocks/mock*.tex'))}
out={p:[] for p in mk}
# NB stems() indices are approximate when mcqx items exist; report the stem text too
for p,v in mk.items():
  for i,t in enumerate(v,1):
    if 'Passage' in t or len(t)<30: continue
    n=norm(t)
    for q,u in [(q,u) for q in list(ch)+list(mk) for u in (ch.get(q) or mk.get(q))]:
      if q==p and u==t: continue
      if q in mk and q>=p: continue   # keep earlier mock's copy
      if difflib.SequenceMatcher(None,n,norm(u)).ratio()>=0.93:
        out[p].append({'stem':t,'dup_of':q,'other':u}); break
for p,l in out.items(): print(p,len(l)); [print('   ',d['dup_of'],'|',d['stem'][:110]) for d in l]
json.dump(out,open('build/verify/mock-dups.json','w'),indent=1)
