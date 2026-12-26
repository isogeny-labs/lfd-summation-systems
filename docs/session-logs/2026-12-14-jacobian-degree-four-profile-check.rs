// LFD-ECC2K130-JACOBIAN: deterministic local qualification, no random seeds.
// rustc +1.85.1 --edition=2021 --test <this file> -o /tmp/quartic
// /tmp/quartic --test-threads=1 --nocapture
#[derive(Clone,Copy)]
struct F { n:u8, modulus:u8 }
impl F {
 fn size(self)->u8 {1<<self.n}
 fn mul(self,mut a:u8,mut b:u8)->u8 {
  let mut r=0; while b!=0 {if b&1!=0 {r^=a;} b>>=1; a<<=1;
  if a&self.size()!=0 {a^=self.modulus;}} r
 }
 fn pow(self,mut a:u8,mut e:u16)->u8 {
  let mut r=1; while e!=0 {if e&1!=0 {r=self.mul(r,a);} a=self.mul(a,a);e>>=1;}r
 }
 fn div(self,a:u8,b:u8)->u8 {assert_ne!(b,0);self.mul(a,self.pow(b,(self.size()-2) as u16))}
 fn tr(self,mut a:u8)->u8 {let mut r=0;for _ in 0..self.n {r^=a;a=self.mul(a,a);}assert!(r<=1);r}
 fn eval(self,k:u8)->u8 {let mut r=0;for i in (0..8).rev(){r=self.mul(r,2)^((k>>i)&1);}r}
}
const Q:[F;3]=[F{n:4,modulus:0x13},F{n:4,modulus:0x19},F{n:4,modulus:0x1f}];
const C:[F;2]=[F{n:3,modulus:0xb},F{n:3,modulus:0xd}];
// Categories are S,T,I (0,1,2). Direct enumeration is the reference.
fn cat(r:u8)->usize {match r {3=>0,1=>1,0=>2,_=>panic!("nonseparable root count")}}
fn roots(f:F,a:u8,c:u8)->u8 {(0..f.size()).filter(|&w|f.pow(w,3)^f.mul(a,w)^c==0).count() as u8}
fn sign(f:F,a:u8,c:u8)->u8 {f.tr(1^f.div(f.pow(a,3),f.pow(c,2)))}
fn incidence(f:F,a:u8,c:u8)->u8 {(1..f.size()).filter(|&w|f.pow(w,2)^f.div(c,w)==a).count() as u8}
fn chi(bit:u8)->i32 {if bit==0 {1}else{-1}}
fn cube(f:F,c:u8)->bool {f.pow(c,5)==1}
fn walsh(f:F,a0:u8,c:u8,lambda:u8)->i32 {
 (0..f.size()).map(|h|chi(sign(f,a0^h,c)^f.tr(f.mul(lambda,h)))).sum()
}
fn L(f:F)->u8 {f.pow(2,4)^2}
fn deriv(f:F)->u8 {let mut d=0;for i in [1,3]{if (f.modulus>>i)&1!=0 {d^=f.pow(2,(i-1) as u16);}}d}
#[test]
fn local_distributions_and_affine_slices(){
 let(mut root_checks,mut slice_checks,mut column_checks,mut crt_checks)=(0,0,0,0);
 for f in Q {
  for c in 1..16 {
   let mut counts=[0;3];
   for a in 0..16 {let r=roots(f,a,c);assert_eq!(r,incidence(f,a,c));assert_eq!(r==1,sign(f,a,c)==1);counts[cat(r)]+=1;root_checks+=1;}
   assert_eq!(counts,if cube(f,c){[1,12,3]}else{[3,6,7]});
   for a0 in 0..16 {
    for lambda in 1..16 {
     let w0=walsh(f,a0,c,0);let w=walsh(f,a0,c,lambda);
     let annihilates=(0..16).filter(|&x|x==0||f.pow(x,3)==f.pow(c,7)).all(|x|f.tr(f.mul(lambda,x))==0);
     assert_eq!(w.abs(),if cube(f,c){if annihilates{8}else{0}}else{4});
     assert_eq!(w0,if cube(f,c){-8}else{4});
     for tau in 0..2 {
      let direct=(0..16).filter(|&h|f.tr(f.mul(lambda,h))==tau&&roots(f,a0^h,c)==1).count() as i32;
      let expected=(16-w0-chi(tau)*w)/4;assert_eq!(direct,expected);
      assert!(if cube(f,c){[4,6,8].contains(&direct)}else{[2,4].contains(&direct)});slice_checks+=1;
     }
    }
   }
  }
  // All determinant residues and nonzero first columns, canonical offsets.
  for p in 1..16 {for b in 0..16 {for v in 0..16 {
   if b==0&&v==0 {continue;}
   let mut counts=[0;3];
   for h in 0..16 {
    let (d,e)=if v==0{(f.mul(b,h),f.div(p,b))}else{(f.div(p,v)^f.mul(b,h),f.mul(v,h))};
    assert_eq!(f.mul(b,e)^f.mul(v,d),p);
    let r=if v==0 {
     let q=f.mul(d,b);
     let n=(0..16).filter(|&z|f.pow(z,2)^f.mul(e,z)^q==0).count() as u8;
     assert_eq!(n==0,f.tr(f.div(q,f.pow(e,2)))==1);1+n
    }else{
     let a=f.div(f.pow(b,2)^f.mul(v,e),f.pow(v,2));
     let c=f.div(p,f.pow(v,2));let r=roots(f,a,c);assert_eq!(r==1,sign(f,a,c)==1);r
    };counts[cat(r)]+=1;column_checks+=1;
   }
   assert_eq!(counts,if v==0{[8,8,0]}else if cube(f,f.div(p,f.pow(v,2))){[1,12,3]}else{[3,6,7]});
   if v==0 {let slope=f.div(f.pow(b,4),f.pow(p,2));
    for lambda in 1..16 {for tau in 0..2 {
     let n=(0..16).filter(|&h|f.tr(f.mul(lambda,h))==tau&&f.tr(f.mul(slope,h))==1).count();
     assert_eq!(n,if lambda==slope{8*tau as usize}else{4});slice_checks+=1;
    }}
   }
  }}}
  let lambda=f.div(1,f.mul(L(f),deriv(f)));
  for h0 in 0..16 {for delta in 0..2 {
   let mut counts=[0;16];for k in 0..(1<<(3+2*delta)){counts[(h0^f.mul(L(f),f.eval(k))) as usize]+=1;}
   for h in 0..16 {assert_eq!(counts[h as usize],if delta==1{2}else if f.tr(f.mul(lambda,h^h0))==0{1}else{0});crt_checks+=1;}
  }}
 }
 println!("root_checks={root_checks} slice_checks={slice_checks} column_checks={column_checks} crt_checks={crt_checks}");
}
#[test]
fn common_lift_boxes(){
 // Synthetic local constants/offsets, no claim of globally realized columns.
 // Include every c in each field through a deterministic cyclic schedule,
 // and matched all-V-zero controls. Shared k is never independently resampled.
 let mut comparisons=0;let mut accepted=0;let mut rejected=0;
 for delta in 0..2 {for offset_poly in 0..32u8 {for case in 0..15u8 {for mask in 0..8u8 {
  let(mut direct_count,mut formula_count,mut cubic_count)=(0,0,0);
  for k in 0..(1<<(3+2*delta)){
   let cubic=C.iter().enumerate().all(|(i,&f)|{
    let c=1+(case+i as u8)%7;let a=f.eval(offset_poly)^f.mul(L(f),f.eval(k));
    let t=sign(f,a,c)==1;assert_eq!(t,roots(f,a,c)==1);t
   });
   if cubic{cubic_count+=1;}
   let mut direct=[0;3];let mut bits=[[0u8;3];3];
   for(i,&f)in Q.iter().enumerate(){
    let h=f.eval(offset_poly)^f.mul(L(f),f.eval(k));
    let (r,t,inc)=if mask&(1<<i)!=0 {
     let b=1+(case+i as u8)%15;let p=1+(case+2*i as u8)%15;let e=f.div(p,b);
     let d=f.mul(b,h);let q=f.mul(d,b);
     let n=(0..16).filter(|&z|f.pow(z,2)^f.mul(e,z)^q==0).count() as u8;
     let t=f.tr(f.mul(f.div(f.pow(b,4),f.pow(p,2)),h));(1+n,t,3-2*t)
    }else{
     let c=1+(case+3*i as u8)%15;(roots(f,h,c),sign(f,h,c),incidence(f,h,c))
    };
    direct[cat(r)]+=1;let s=(inc-t)/3;bits[i]=[s,t,1-s-t];assert_eq!(bits[i][cat(r)],1);
   }
   let gate=direct==[1,1,1];
   let mut perm=0u8;for i in 0..3 {for j in 0..3 {if i!=j {let l=3-i-j;perm+=bits[i][0]*bits[j][1]*bits[l][2];}}}
   assert_eq!(perm,gate as u8);assert!(perm<=1);
   if cubic&&gate{direct_count+=1;} if cubic{formula_count+=perm as usize;}
   comparisons+=1;
  }
  assert_eq!(direct_count,formula_count);assert!(direct_count<=cubic_count);
  if mask==7{assert_eq!(direct_count,0);}
  if direct_count>0{accepted+=1;}else{rejected+=1;}
 }}}}
 assert!(accepted>0&&rejected>0);println!("common_lift_comparisons={comparisons} accepted_boxes={accepted} rejected_boxes={rejected}");
}
