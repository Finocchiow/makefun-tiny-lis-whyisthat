import glob
from bisect import*
f=glob.glob('/input/*')[0]
a=map(int,open(f).read().split())
t=next(a);r=[]
for _ in range(t):
 n=next(a);d=[]
 for _ in range(n):
  x=next(a);j=bisect_left(d,x);d[j:j+1]=x,
 r+=str(len(d)),
open('/output/'+f[7:-3]+'.out','w').write('\n'.join(r)+'\n')
