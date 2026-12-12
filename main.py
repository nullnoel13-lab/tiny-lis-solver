from glob import*
from bisect import*
f=glob('/input/*')[0]
a=[*map(int,open(f).read().split())][::-1];p=a.pop;b=bisect_left;w=open('/output'+f[6:-2]+'out','w').write
p()
while a:
 t=[9e9]*p()
 for _ in t:x=p();t[b(t,x)]=x
 w(f'{b(t,9e9)}\n')
