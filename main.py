import bisect,glob
f,=glob.glob('/input/*')
a=[*map(int,open(f).read().split())]
g=open('/output/'+f[7:-2]+'out','w');j=1
while a[j:]:
 t=[]
 for x in a[j+1:(j:=j+a[j]+1)]:
  p=bisect.bisect(t,x-1);t[p:p+1]=x,
 print(len(t),file=g)