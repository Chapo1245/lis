import bisect,glob
f=glob.glob('/input/*')[0]
w=open('/output/'+f[7:-2]+'out','w')
for s in open(f).readlines()[2::2]:
 d=[]
 for x in map(int,s.split()):
  j=bisect.bisect_left(d,x);d[j:j+1]=[x]
 print(len(d),file=w)
