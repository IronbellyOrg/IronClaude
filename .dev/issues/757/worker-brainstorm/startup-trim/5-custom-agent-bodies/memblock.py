import sys,re
t=sys.argv[1]
for line in open(t):
    i=line.find('# Persistent Agent Memory')
    if i<0: continue
    seg=line[i:i+30000].replace('\\n','\n')
    # end: next section unlikely; find end of memory block heuristically at first '"' not escaped
    j=seg.find('","')
    seg=seg[:j] if j>0 else seg
    print('LEN',len(seg))
    for l in seg.split('\n'):
        if l.startswith('#') or l.startswith('- ') and len(l)<90: print(l[:110])
    break
