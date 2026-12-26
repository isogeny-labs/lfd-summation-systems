// Deterministic replay of the frozen F8 point control (no target inputs).
// rustc +1.85.1 --edition=2021 -O this-file.rs -o small-trace-replay
type F = u8;
fn mul(mut a:F,mut b:F)->F {let mut c=0;while b!=0 {if b&1!=0 {c^=a;} b>>=1;a<<=1;if a&8!=0 {a^=0b1011;}}c}
fn sq(a:F)->F {mul(a,a)}
fn div(a:F,b:F)->F {assert_ne!(b,0);let inv=(1..8).find(|&x|mul(x,b)==1).unwrap();mul(a,inv)}
type P=Option<(F,F)>;
const O:P=None;
fn on(p:P)->bool {match p {None=>true,Some((x,y))=>sq(y)^mul(x,y)==mul(sq(x),x)^sq(x)^1}}
fn neg(p:P)->P {p.map(|(x,y)|(x,x^y))}
fn add(p:P,q:P)->P {
 let (Some((x,y)),Some((u,v)))=(p,q) else {return p.or(q)};
 let l=if x==u {if y!=v||x==0 {return O;} x^div(y,x)} else {div(y^v,x^u)};
 let z=sq(l)^l^x^u^1;
 let w=mul(l,x^z)^z^y;
 let out=Some((z,w));assert!(on(out));out
}
fn sm(n:u8,p:P)->P {(0..n).fold(O,|a,_|add(a,p))}
fn s(p:P)->P {p.map(|(x,y)|(sq(x),sq(y)))}
type Pair=[P;2];
fn plus(a:Pair,b:Pair)->Pair {[add(a[0],b[0]),add(a[1],b[1])]}
fn minus(a:Pair,b:Pair)->Pair {plus(a,[neg(b[0]),neg(b[1])])}
fn shift(a:Pair)->Pair {[neg(a[1]),add(a[0],neg(a[1]))]}
fn shift_inv(a:Pair)->Pair {shift(shift(a))}
fn frob(a:Pair)->Pair {shift([s(a[0]),s(a[1])])}
fn frame(a:Pair)->Pair {[add(a[0],a[1]),a[1]]}
fn embed(a:Pair)->[P;3] {[a[0],add(a[1],neg(a[0])),neg(a[1])]}
fn subgroup(g:Pair)->Vec<Pair> {(0..7).map(|n|[sm(n,g[0]),sm(n,g[1])]).collect()}
fn same(a:Pair,b:Pair,k:&[Pair])->bool {k.contains(&minus(a,b))}
fn reps(points:&[Pair],k:&[Pair])->Vec<Pair> {let mut out=Vec::new();for &p in points {if !out.iter().any(|&q|same(p,q,k)){out.push(p)}}out}
fn projective(a:[F;2],b:[F;2])->bool {a!=[0,0]&&b!=[0,0]&&mul(a[0],b[1])==mul(a[1],b[0])}
fn main(){
 let mut pts=vec![O];for x in 0..8 {for y in 0..8 {if on(Some((x,y))){pts.push(Some((x,y)))}}}
 assert_eq!(pts.len(),14);
 // Exhaustive group-law checks on the small curve.
 for &p in &pts {assert_eq!(add(p,O),p);assert_eq!(add(p,neg(p)),O);for &q in &pts {assert_eq!(add(p,q),add(q,p));for &r in &pts {assert_eq!(add(add(p,q),r),add(p,add(q,r)));}}}
 let p=Some((2,5));let q=Some((3,3));let t=Some((0,1));
 assert!(on(p));assert_eq!(add(p,p),q);assert_eq!(sm(7,q),O);assert_ne!(q,O);assert_eq!(s(q),sm(4,q));assert_eq!(sm(2,t),O);
 let k=[q,sm(3,q)];let w=[q,sm(5,q)];
 let a=subgroup(k);let b=subgroup(w);
 assert_eq!(a.iter().filter(|p|b.contains(p)).count(),1);
 for g in [&a,&b] {for (i,&x) in g.iter().enumerate(){assert!(!g[..i].contains(&x));assert!(g.contains(&frob(x)));}}
 let u=[q,q];let z=frame(u);
 let delta=minus(frob(z),z);assert_eq!(delta,k);assert!(same(frob(z),z,&a));assert!(!same(frob(z),z,&b));assert!(!a.contains(&z));
 assert_eq!([sm(7,delta[0]),sm(7,delta[1])],[O,O]);assert_ne!([s(u[0]),s(u[1])],u);
 let wrong=minus(shift_inv([s(z[0]),s(z[1])]),z);assert_eq!(wrong,w);assert!(!a.contains(&wrong));assert!(b.contains(&wrong));
 let v=frame([t,O]);for g in [&a,&b] {assert!(!same(frob(v),v,g));assert!(same(frob(frob(frob(v))),v,g));}
 let mut pairs=Vec::new();for &x in &pts {for &y in &pts {let h=[x,y];pairs.push(h);let e=embed(h);assert_eq!(embed(frob(h)),[s(e[2]),s(e[0]),s(e[1])]);assert_eq!(frob(frob(frob(h))),h);}}
 assert_eq!(pairs.len(),196);
 // Independent coset enumeration: literal subgroup lists, not scalar annihilation.
 for (g,expected) in [(&a,7usize),(&b,1usize)] {
   let cosets=reps(&pairs,g);assert_eq!(cosets.len(),28);
   let mut fixed=0;for &c in &cosets {let members:Vec<_>=pairs.iter().filter(|&&x|same(x,c,g)).collect();assert_eq!(members.len(),7);let f=same(frob(c),c,g);if f {fixed+=1;}for &&x in &members {assert_eq!(same(frob(x),x,g),f);}}
   assert_eq!(fixed,expected);let fixed_reps=pairs.iter().filter(|&&x|same(frob(x),x,g)).count();assert_eq!(fixed_reps,7*expected);
   println!("cosets={} fixed_cosets={} period3_cosets={} fixed_representatives={}",cosets.len(),fixed,28-fixed,fixed_reps);
 }
 let normal=[2,2^4];let transport=|a:[F;2]|[a[0]^a[1],a[0]];
 assert!(projective([sq(normal[0]),sq(normal[1])],transport(normal)));assert!(!projective([sq(normal[0]),sq(normal[1])],normal));
 assert!(!projective([1,0],transport([1,0])));
 println!("PASS fixed F8 curve, 196 tuple rotations, both seven-element kernels, exact period and covector controls");
}
