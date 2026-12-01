// Deterministic exact controls; no external crates or randomness.
// Elements a+b*u of F16, a,b in F4 represented in two bits, u^2+u=w.
const W: u8 = 2;
const C: u8 = 3;
const U: u8 = 4;
type Pt = Option<(u8,u8)>;
fn m4(mut a:u8,mut b:u8)->u8 {let mut r=0;while b!=0 {if b&1!=0 {r^=a;} b>>=1;a<<=1;if a&4!=0{a^=7;}}r}
fn m(a:u8,b:u8)->u8 {let (a0,a1,b0,b1)=(a&3,a>>2,b&3,b>>2);let t=m4(a1,b1);(m4(a0,b0)^m4(t,W))|((m4(a0,b1)^m4(a1,b0)^t)<<2)}
fn sq(a:u8)->u8 {m(a,a)}
fn pow(mut a:u8,mut n:u8)->u8 {let mut r=1;while n>0 {if n&1!=0{r=m(r,a);}a=sq(a);n>>=1;}r}
fn div(a:u8,b:u8)->u8 {assert_ne!(b,0);m(a,pow(b,14))}
fn neg(p:Pt)->Pt {p.map(|(x,y)|(x,x^y))}
fn add(p:Pt,q:Pt,a2:u8)->Pt {match(p,q){(None,_)=>q,(_,None)=>p,(Some((x,y)),Some((z,t)))=>{let l;if x==z {if y!=t||x==0{return None;}l=x^div(y,x);}else{l=div(y^t,x^z);}let xx=sq(l)^l^x^z^a2;Some((xx,m(l,x^xx)^xx^y))}}}
fn on(p:Pt,a2:u8,a4:u8,a6:u8)->bool {p.map_or(true,|(x,y)|sq(y)^m(x,y)==m(sq(x),x)^m(a2,sq(x))^m(a4,x)^a6)}
fn points(q:u8,a2:u8,a4:u8,a6:u8)->Vec<Pt>{let mut v=vec![None];for x in 0..q{for y in 0..q{let p=Some((x,y));if on(p,a2,a4,a6){v.push(p)}}}v}
fn f(q:Pt)->u8 {q.map_or(0,|(x,_)|div(1,x^C))}
fn phi(q:Pt)->Pt {match q{None=>None,Some((x,y))=>{let d=x^C;if d==0{return None;}let a=1^div(C,sq(d));let b=div(1,sq(d))^div(m(C,sq(x)),m(sq(d),d));Some((m(x,a),m(y,a)^b))}}}
fn main(){assert_eq!(sq(W)^W^1,0);assert_eq!(sq(U)^U,W);assert_eq!(pow(U,4),U^1);for a2 in [0,W]{let p=Some((C,if a2==0{m(C,U)}else{0}));let np=neg(p);assert!(on(p,a2,0,W));assert_eq!(add(p,p,a2),np);assert_eq!(add(p,np,a2),None);let kernel=[None,p,np];let frob=p.map(|(x,y)|(pow(x,4),pow(y,4)));assert_eq!(frob,if a2==0{np}else{p});let src=points(16,a2,0,W);let dst=points(16,a2,C,1);assert_eq!(src.len(),dst.len());for q in src{let img=phi(q);assert!(on(img,a2,C,1));assert_eq!(img.is_none(),kernel.contains(&q));for k in kernel{assert_eq!(phi(add(q,k,a2)),img);}if !kernel.contains(&q){let (x,y)=q.unwrap();let (xp,yp)=add(q,p,a2).unwrap();let (xm,ym)=add(q,np,a2).unwrap();assert_eq!(img,Some((x^xp^xm,y^yp^ym^C)));let (fv,g,h)=(f(q),f(add(q,p,a2)),f(add(q,np,a2)));assert_eq!(fv^g^h,W);assert_eq!(h,W^fv^g);if a2==0{let v=m(U,g)^m(U^1,h);let vp=m(U,h)^m(U^1,fv);let vm=m(U,fv)^m(U^1,g);assert_eq!(v^vp^vm,W);}}}let rational=points(4,a2,0,W);let mut images:Vec<Pt>=rational.iter().map(|&q|phi(q)).collect();images.sort();images.dedup();let zeros=rational.iter().filter(|&&q|phi(q).is_none()).count();if a2==0{assert_eq!((rational.len(),images.len(),zeros),(4,4,1));assert_eq!(phi(Some((0,C))),Some((0,1)));assert_eq!(phi(Some((W,1))),Some((C,1)));assert_eq!(phi(Some((W,C))),Some((C,W)));}else{assert_eq!((rational.len(),images.len(),zeros),(6,2,3));}assert_eq!(points(4,a2,C,1).len(),rational.len());println!("a2={a2}: rational={}, images={}, theta pullback zeros={zeros}",rational.len(),images.len());}println!("exact deterministic controls passed");}
