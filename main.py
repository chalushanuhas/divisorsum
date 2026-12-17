

import os
from math import gcd, prod
from functools import cache
from collections import Counter

def P(n):
 d=n-1;s=(d&-d).bit_length()-1;d>>=s
 for a in range(2,38):
  x=pow(a,d,n)
  if x in(1,n-1):continue
  for _ in range(s-1):
   x=x*x%n
   if x==n-1:break
  else:return 0
 return 1

def R(n):
 for c in range(1,99):
  y=r=q=g=1
  while g<2:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0
   while k<r and g<2:
    z=y
    for _ in range(min(99,r-k)):y=(y*y+c)%n;q=q*(x-y)%n
    g=gcd(q,n);k+=99
   r*=2
  if g==n:
   g=1
   while g<2:z=(z*z+c)%n;g=gcd(x-z,n)
  if g<n:return g

def F(n):
 if P(n):return [n]
 d=R(n)
 return F(d)+F(n//d)
@cache
def S(n):
 f=[]
 for p in range(2,99):
  if p*p>n:break
  while n%p<1:f+=p,;n//=p
 if n>1:f+=[n] if p*p>n else F(n)
 return prod((p**(e+1)-1)//(p-1)for p,e in Counter(f).items())
f=os.listdir('/input')[0]
a=list(map(int,open('/input/'+f).read().split()))
open('/output/'+f[:-2]+'out','w').write('\n'.join(map(str,map(S,a[1:])))+'\n')