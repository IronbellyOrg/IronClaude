import sys,json
t=sys.argv[1]
for line in open(t):
    i=line.find('# Persistent Agent Memory')
    if i<0: continue
    k=line.find('currently empty',i)
    seg=line[i:k+85].replace('\\n','\n').replace('\\"','"') if k>0 else ''
    print('chars from heading to end-of-empty-note:',len(seg)); print(seg[-220:]); break
