from bisect import*
import os
f=os.listdir('/input')[0]
a=[*map(int,open('/input/'+f).read().split())];r='';p=1
while p<len(a):
 t=[]
 for x in a[p+1:][:a[p]]:
  j=bisect_left(t,x);t[j:j+1]=x,
 p+=a[p]+1;r+=f'{len(t)}\n'
open(f'/output/{f[:-2]}out','w').write(r)
