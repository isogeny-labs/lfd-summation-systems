// Deterministic degree-three graph-section control, not a target evaluator.
// Pinned command: rustc +1.85.1 --edition=2021 --test this_file.rs -o replay && ./replay --nocapture
// Field: F2[z]/(z^8+z^4+z^3+z+1); least byte root/solution.
// No randomness; no target inputs.
type F = u8;
type Pt = Option<(F,F)>;
fn mul(mut a:F,mut b:F)->F {
    let mut c=0;
    for _ in 0..8 { if b&1!=0 {c^=a;} let high=a&128!=0; a<<=1; if high {a^=0x1b;} b>>=1; } c
}
fn pow(mut a:F,mut n:u16)->F {let mut b=1;while n>0 {if n&1!=0 {b=mul(b,a);} a=mul(a,a);n>>=1;}b}
fn div(a:F,b:F)->F {assert_ne!(b,0);mul(a,pow(b,254))}
fn sq(a:F)->F {mul(a,a)}
fn on(p:Pt)->bool { match p {None=>true,Some((x,y))=>sq(y)^mul(x,y)==mul(sq(x),x)^1} }
fn neg(p:Pt)->Pt {p.map(|(x,y)|(x,x^y))}
fn add(p:Pt,q:Pt)->Pt {
    let (x,y)=match p {None=>return q,Some(v)=>v};
    let (u,v)=match q {None=>return p,Some(v)=>v};
    if x==u && (y!=v || x==0) {return None;}
    let l=if x==u {x^div(y,x)} else {div(y^v,x^u)};
    let X=sq(l)^l^x^u;
    let Y=mul(l,x^X)^X^y;
    let out=Some((X,Y));assert!(on(out));out
}
fn f([a,b,c]:[F;3],p:Pt)->F {match p{None=>b,Some((x,y))=>mul(a,x)^mul(b,y)^c}}
fn chord(p:Pt,q:Pt)->[F;3] {
    let (x,y)=p.unwrap();let (u,v)=q.unwrap();assert_ne!(x,u);
    let a=div(y^v,x^u);[a,1,y^mul(a,x)]
}
fn setup()->(Pt,Pt,[[F;3];3]) {
    // Check every nonzero byte has an inverse, which also verifies the field.
    for n in 1..=255u8 {assert_eq!(mul(n,pow(n,254)),1);}
    let a=(0..=255u8).find(|&x|pow(x,4)^pow(x,3)^1==0).unwrap();
    let b=(0..=255u8).find(|&y|on(Some((a,y)))).unwrap();
    let t=Some((a,b));let s=Some((sq(a),sq(b)));
    assert_eq!(add(t,t),neg(t));assert_eq!(add(s,s),neg(s));assert_ne!(s,t);assert_ne!(s,neg(t));
    let lines=[[1,0,a],chord(s,add(s,t)),chord(neg(s),add(neg(s),t))];
    (t,s,lines)
}
fn points()->Vec<Pt> {
    let mut p=vec![None];for x in 0..=255u8 {for y in 0..=255u8 {let q=Some((x,y));if on(q){p.push(q);}}}p
}
fn num(l:[[F;3];3],i:usize,j:usize,p:Pt,q:Pt)->F {mul(f(l[i],p),f(l[j],q))^mul(f(l[j],p),f(l[i],q))}
#[test]
fn actual_cosets_and_characters(){
    let (t,s,l)=setup();let ps=points();
    let centers=[None,s,neg(s)];let mut eig=[1u8;3];let mut counts=[0usize;3];
    for i in 0..3 {
        let coset=[centers[i],add(centers[i],t),add(centers[i],neg(t))];
        for &p in &ps {assert_eq!(f(l[i],p)==0,coset.contains(&p));}
        // Ratio f_i/f_0 is a rational function: evaluation independent of projective scale.
        // Its T-shift factor measures the eigencharacter (or inverse, by action convention).
        if i==0 {continue;}
        let mut character=None;
        for &p in &ps {let q=add(p,t);let (a,b,c,d)=(f(l[i],p),f(l[0],p),f(l[i],q),f(l[0],q));
            if a==0||b==0||c==0||d==0{continue;}
            let e=div(mul(c,b),mul(d,a));if let Some(old)=character {assert_eq!(old,e);}else{character=Some(e);}
            counts[i]+=1;
        }
        eig[i]=character.unwrap();assert!(counts[i]>0);assert_ne!(eig[i],1);assert_eq!(pow(eig[i],3),1);
    }
    assert_ne!(eig[1],eig[2]);assert_eq!(mul(eig[1],eig[2]),1);
    let selected=div(1,eig[1]);
    assert_eq!(mul(selected,mul(eig[0],eig[1])),1);
    assert_ne!(mul(selected,mul(eig[0],eig[2])),1);
    assert_ne!(mul(selected,mul(eig[1],eig[2])),1);
    for &p in &ps {for (i,j) in [(0,1),(0,2),(1,2)] {assert_eq!(num(l,i,j,p,p),0);}}
    println!("T={t:?} S={s:?} lines={l:?} points={} eigen={eig:?} ratio_checks={counts:?}",ps.len());
}
type J=[F;4];
fn times(a:J,b:J)->J{let mut c=[0;4];for i in 0..4{for j in 0..4-i{c[i+j]^=mul(a[i],b[j]);}}c}
fn unit_div(a:J,b:J)->J{assert_ne!(b[0],0);let mut c=[0;4];for i in 0..4 {let mut v=a[i];for j in 1..=i{v^=mul(b[j],c[i-j]);}c[i]=div(v,b[0]);}assert_eq!(times(b,c),a);c}
// Actual chart Y=1 at O: t=c*z, w=t^3 modulo z^4.
fn ratio(l:[[F;3];3],c:F)->J{
    let t=[0,c,0,0];let w=times(times(t,t),t);
    let mut ff=[[0;4];2];for i in 0..2{for k in 0..4{ff[i][k]=mul(l[i][0],t[k])^mul(l[i][2],w[k]);}ff[i][0]^=l[i][1];}
    unit_div(ff[0],ff[1])
}
#[test]
fn boundary_division_and_smooth_control(){
    let (t,s,l)=setup();let alpha=t.unwrap().0;let a=l[1][0];let b=sq(a)^alpha;
    let mut tested=0;let mut censored=0;
    // All 256^2 directions, deterministic, no sampled or randomized claims.
    let rs:Vec<J>=(0..=255u8).map(|c|ratio(l,c)).collect();
    for c in 0..=255u8 {for d in 0..=255u8{
        let r=rs[c as usize];let q=rs[d as usize];let n=[r[0]^q[0],r[1]^q[1],r[2]^q[2],r[3]^q[3]];
        assert_eq!(n[0],0);
        if c==d {assert_eq!(n,[0;4]);censored+=1;continue;}
        let h=[div(n[1],c^d),div(n[2],c^d),div(n[3],c^d)];
        assert_eq!(h,[1,mul(a,c^d),mul(b,sq(c)^mul(c,d)^sq(d))]);tested+=1;
    }}
    assert_eq!((tested,censored),(65280,256));
    assert_eq!(num(l,0,1,None,None),0);assert_ne!(num(l,0,1,None,s),0);assert_eq!(num(l,0,1,None,t),0);
    // At T use x-alpha as local parameter: partial F/partial y=x=alpha !=0.
    // r=f0/f1 has nonzero first coefficient, so the off-diagonal zero is smooth.
    assert_ne!(alpha,0);let slope=div(1,f(l[1],t));assert_ne!(slope,0);
    println!("a={a:02x} quadratic={b:02x} transverse={tested} censored={censored} slope={slope:02x}");
}
