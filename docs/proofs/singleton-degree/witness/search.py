from itertools import combinations
from random import Random
def rem(x,p):
 while x.bit_length()>=p.bit_length(): x^=p<<(x.bit_length()-p.bit_length())
 return x
def mul(x,y,p):
 z=0
 while y:
  if y&1:z^=x
  x<<=1;y>>=1
 return rem(z,p)
def mod(n):
 # Rabin test
 for p in range((1<<n)+1,2<<n,2):
  x=2
  for i in range(n//2):
   x=mul(x,x,p);a,b=x^2,p
   while b:a,b=b,rem(a,b)
   if a!=1:break
  else:return p
def trace(x,p):
 z=0
 for _ in range(p.bit_length()-1):
  z^=x;x=mul(x,x,p)
 return z
def span(U):
 S=[0]
 for u in U:S.extend([s^u for s in S])
 return S
def generate(k):
 p=mod(2*k);rng=Random(k)
 while True:
  U=[];A={0}
  while len(U)<k:
   x=rng.randrange(1<<(2*k))
   if trace(x,p) or x in A or x^1 in A:continue
   U.append(x)
   A|={x^y for y in A}
  a=mul(U[0],U[0],p)
  yield U,mul(a,a,p)^a,p
def bits(m):
 while m:
  b=m&-m;yield b.bit_length()-1;m^=b
def equations(U,b,p):
 k=len(U);R=[set() for _ in range(p.bit_length()-1)]
 def add(v,m):
  for i in bits(v):R[i].symmetric_difference_update([m])
 add(b,0)
 for i,x in enumerate(U):
  add(mul(x,x,p),1<<i);add(mul(x,x,p),1<<(i+k))
  for j,y in enumerate(U):
   t=mul(x,y,p);add(mul(t,t,p)^t,(1<<i)|(1<<(j+k)))
 return R
def insert(B,v):
 while v:
  i=v.bit_length()-1
  if i not in B:B[i]=v;return True
  v^=B[i]
 return False
def mons(n,d):
 return [sum(1<<i for i in s) for j in range(d+1) for s in combinations(range(n),j)]
def closure(U,b,p,D):
 n=len(U)*2;M=mons(n,D);I={m:j for j,m in enumerate(M)}
 end=len(mons(n,D-1));low=1+n;B={}
 for f in equations(U,b,p):
  for a in mons(n,D-2):
   r=0
   for m in f:r^=1<<I[m|a]
   insert(B,r)
 done=set();hist=[]
 while True:
  L=[i for i in B if i<end]
  hist.append((len(B),len(L),sum(i<low for i in L)))
  todo=set(L)-done
  if not todo or hist[-1][2]>=n:break
  for i in todo:
   f=[M[t] for t in bits(B[i])]
   for j in range(n):
    r=0
    for m in f:r^=1<<I[(1<<j)|m]
    insert(B,r)
  done.update(todo)
 return hist
if __name__=='__main__':
 for k in [9,10,11,12,13,14]:
  U,b,p=next(generate(k))
  print(k,U,b,p,flush=True)
  print(closure(U,b,p,4),flush=True)
