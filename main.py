import glob,bisect
o=open(glob.glob('/input/*')[0].replace('in','out'),'w')
a=open(glob.glob('/input/*')[0]);next(a)
for l in a:
 d=[]
 for x in map(int,next(a).split()):i=bisect.bisect_left(d,x);d[i:i+1]=[x]
 print(len(d),file=o)