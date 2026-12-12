import subprocess,unittest,random
from search import *
from sample import unique,save,roots
from bounds import *
from zero import count

class Check(unittest.TestCase):
 def test_count(self):
  for k in (4,5,6,7,8):
   gen=generate(k)
   for _ in range(3):
    U,b,p=next(gen)
    self.assertEqual(sum(1<<h for s,x,h in roots(U,b,p)),
                     sum(1+(i!=j) for i,j in count(U,b,p)))
 def test_change(self):
  for k in (5,7):
   _,U,b,p=unique(k)
   for D in (2,3,4):
    a=closure(U,b,p,D)
    v=U.copy();v[0]^=v[2];v.reverse()
    self.assertEqual(a,closure(v,b,p,D))
 def test_cpp(self):
  for k in (4,5,7):
   _,U,b,p=unique(k)
   for D in (2,3,4):
    rows=equations(U,b,p)
    lines=[f'{2*k} {len(rows)}']+[' '.join(map(str,[len(r),*r])) for r in rows]
    raw=subprocess.check_output(['./cap',str(D)],input='\n'.join(lines),text=True)
    self.assertEqual([tuple(map(int,r.split()[3:])) for r in raw.splitlines()],closure(U,b,p,D))
 def test_bound(self):
  for k in range(2,7):
   _,U,b,p=unique(k)
   d,r=dimensions(U,b,p)
   self.assertEqual(closure(U,b,p,min(4,cap_bound(d,r)))[-1][-1],2*k)
 def test_moduli(self):
  for k in (7,12,13,14,15,16,17,18):
   p=mod(2*k)
   self.assertTrue(all(rem(p,d) for d in range(2,1<<(k+1))))
if __name__=='__main__':unittest.main()
