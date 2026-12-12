from bisect import*
from glob import*;f=glob('/input/*')[0]
a=map(int,open(f).read().split());n=next;r='';t=[]
for _ in[0]*n(a):
 for x in map(n,[a]*n(a)):i=bisect_left(t,x);t[i:i+1]=x,
 r+=f'{len(t)}\n';t=[]
open('/output'+f[6:-2]+'out','w').write(r)