import bisect,glob
f,=glob.glob('/input/*')
a=map(int,open(f).read().split());next(a)
g=open('/output'+f[6:-2]+'out','w')
for n in a:
 t=[]
 for x in[0]*n:x=next(a);p=bisect.bisect(t,x-1);t[p:p+1]=x,
 print(len(t),file=g)