from search import *
def count(U,b,p):
 k=len(U)
 S=span(U)
 T=[mul(u,u,p) for u in S]
 z=[]
 for i,x in enumerate(U):
  a=mul(x,x,p)
  z.append(span([mul(a,mul(y,y,p),p)^mul(x,y,p) for y in U]))
 pairs=[]
 for ix in range(len(S)):
  t=b^T[ix]
  v=[z[j] for j in bits(ix)]
  for j in range(ix+1):
   a=t^T[j]
   for w in v:a^=w[j]
   if not a:pairs.append((ix,j))
 return pairs
if __name__=='__main__':
 for k in [9,10,11,12]:
  gen=generate(k)
  for i in range(6):
   U,b,p=next(gen)
   a=count(U,b,p)
   print(k,i,a,flush=True)
   if len(a)==1:break
