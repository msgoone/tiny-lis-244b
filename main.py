from bisect import*
from glob import*
f,=glob('/input/*')
d=map(int,open(f,'rb').read().split());next(d);r=''
for n in d:
 t=[]
 while n:n-=1;x=next(d);t[(i:=bisect(t,x-1)):i+1]=[x]
 r+=f'{len(t)}\n'
open('/output/'+f[7:-2]+'out','w').write(r)
