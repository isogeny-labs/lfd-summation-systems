from search import *
def roots(U,b,p):
 # s=x+y fixed. Solve T(x^2+sx)=s^2+b by columns.
 def T(x):return mul(x,x,p)^x
 k=len(U)
 S=span(U)
 a=[mul(x,x,p) for x in U]
 A=span(a)
 Z=[span([T(mul(x,y,p)) for y in U]) for x in U]
 a=list(map(T,a))
 for idx in range(1<<k):
  L={}
  for j in range(k):
   v=((a[j]^Z[j][idx])<<k)|(1<<j)
   while v>>k:
    i=v.bit_length()
    if i not in L:L[i]=v;break
    v^=L[i]
  w=(A[idx]^b)<<k
  while w>>k and w.bit_length() in L:w^=L[w.bit_length()]
  if not w>>k:yield idx,w,k-len(L)
def unique(k):
 for trial,(U,b,p) in enumerate(generate(k)):
  it=roots(U,b,p)
  if next(it)==(0,1,0) and next(it,None)==None:return trial,U,b,p
def save(k,U,b,p):
 R=equations(U,b,p)
 with open(f'rows{k}.txt','w') as f:
  print(2*len(U),len(R),file=f)
  for r in R:print(len(r),*sorted(r),file=f)
if __name__=='__main__':
 for k in [7,12,13,14,15,16,17,18]:
  trial,U,b,p=unique(k)
  print(k,trial,U,b,p,flush=True);save(k,U,b,p)
