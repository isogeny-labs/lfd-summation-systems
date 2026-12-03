//! Deterministic dimension-two control, uncompiled at authoring.
//! Frozen input: F8 receipt 9cced54a84e533205039e9e6152ec07978c7196d;
//! explicit-map proof and noncircular zero bound in adjacent notes.
type F = u16;
type Pt = Option<(F,F)>;
const Q: F = 4096;
const POLY: F = 0x1053;
const N: usize = 271;
fn mul(mut a:F,mut b:F)->F {
    let mut z=0;
    while b!=0 { if b&1!=0 {z^=a;} b>>=1; a<<=1; if a&Q!=0 {a^=POLY;} }
    z
}
fn sq(a:F)->F {mul(a,a)}
fn pow(mut a:F,mut n:u16)->F {
    let mut z=1;
    while n!=0 {if n&1!=0 {z=mul(z,a);} n>>=1; a=sq(a);}
    z
}
fn div(a:F,b:F)->F {assert_ne!(b,0);mul(a,pow(b,Q-2))}
fn neg(p:Pt)->Pt {p.map(|(x,y)|(x,x^y))}
fn on(p:Pt)->bool {p.map_or(true,|(x,y)|sq(y)^mul(x,y)==mul(sq(x),x)^1)}
fn add(p:Pt,q:Pt)->Pt {
    match (p,q) {
        (None,q)|(q,None)=>q,
        (Some((x,y)),Some((u,v)))=>{
            let l=if x==u {
                if y!=v {assert_eq!(v,x^y);return None;}
                if x==0 {return None;}
                x^div(y,x)
            } else {div(y^v,x^u)};
            let w=sq(l)^l^x^u;
            let out=Some((w,mul(l,x^w)^w^y));
            assert!(on(out));out
        }
    }
}
fn triple(p:Pt)->Pt {add(add(p,p),p)}
fn frob(p:Pt)->Pt {p.map(|(x,y)|(sq(x),sq(y)))}
fn c(p:Pt)->Pt {add(frob(p),neg(p))}
fn regular(p:Pt)->bool {matches!(p,Some((x,_)) if x!=0)}
fn idx(p:Pt)->usize {match p {None=>0,Some((x,y))=>1+usize::from(x)*usize::from(Q)+usize::from(y)}}
fn h(u:F)->F {mul(sq(u),u)^u^1}
fn f(a:F,u:F,v:F)->Pt {
    let b=sq(a);let c=sq(b);
    assert_ne!(h(u),0);
    let r=div(mul(mul(pow(a,6),sq(u^b)),u^c),u^a);
    let g=mul(pow(a,3),u)^div(b,u^b)^a;
    let p=Some((r,1^mul(r,v^g)));
    assert!(on(p));p
}
fn inner(p:Pt)->[F;15] {
    let(x,y)=p.unwrap();assert_ne!(x,0);
    let mut v=[0;15];v[0]=1;
    for i in 1..8 {v[i]=mul(v[i-1],x);}
    for i in 0..6 {v[8+i]=mul(v[i],y);}
    v[14]=div(y^1,x);v
}
fn outer(p:Pt)->[F;3] {
    let(x,y)=p.unwrap();assert_ne!(x,0);[1,x,div(y^1,x)]
}
fn eval(col:&[F;45],x:Pt,y:Pt)->F {
    let a=outer(x);let b=inner(y);let mut v=0;
    for i in 0..3 {for j in 0..15 {v^=mul(mul(a[i],b[j]),col[15*i+j]);}}
    v
}
fn embed(code:F,t:F)->F {
    (if code&1!=0 {1}else{0}) ^ (if code&2!=0 {t}else{0}) ^
    (if code&4!=0 {sq(t)}else{0})
}
fn main() {
    // Trial division by every monic polynomial up to half the degree.
    for d in 1..=6 {for low in 0..(1u16<<d) {
        let g=(1u16<<d)|low;let mut rem=POLY;
        for i in (d..=12).rev() {if rem&(1<<i)!=0 {rem^=g<<(i-d);}}
        assert_ne!(rem,0,"reducible modulus");
    }}
    for a in 1..Q {assert_eq!(mul(a,pow(a,Q-2)),1);}
    let roots:Vec<F>=(0..Q).filter(|&t|pow(t,3)^sq(t)^1==0).collect();
    assert_eq!(roots.len(),3);let t=roots[0];
    let e:[F;8]=std::array::from_fn(|i|embed(i as F,t));
    assert_eq!((0..7).map(|i|pow(t,i)).collect::<Vec<_>>(),[e[1],e[2],e[4],e[5],e[7],e[3],e[6]]);
    for a in 0..8 {for b in 0..8 {
        let mut x=a as u16;let mut y=b as u16;let mut z=0;
        while y!=0 {if y&1!=0 {z^=x;} y>>=1;x<<=1;if x&8!=0{x^=13;}}
        assert_eq!(mul(e[a],e[b]),e[z as usize]);
    }}
    // AS table: every possible v in increasing binary encoding.
    let mut as_roots=vec![Vec::<F>::new();usize::from(Q)];
    for v in 0..Q {as_roots[usize::from(sq(v)^v)].push(v);}
    assert!(as_roots.iter().all(|r|r.is_empty()||r.len()==2));
    // E(F4096): O, (0,1), then increasing x and y.
    let mut points=vec![None,Some((0,1))];
    for x in 1..Q {
        let rhs=div(mul(sq(x),x)^1,sq(x));
        let mut ys:Vec<F>=as_roots[usize::from(rhs)].iter().map(|&v|mul(x,v)).collect();
        ys.sort_unstable();
        for y in ys {points.push(Some((x,y)));}
    }
    assert!(points.iter().all(|&p|on(p)));
    assert_eq!(points.len(),4144);
    // Indexed [3] fibers, O encoded separately; no nested point search.
    let mut lifts=std::collections::BTreeMap::<usize,Vec<Pt>>::new();
    for &p in &points {lifts.entry(idx(triple(p))).or_default().push(p);}
    assert_eq!(points.len()%3,1);
    assert_eq!(lifts.len(),points.len());
    assert!(lifts.values().all(|v|v.len()==1));
    assert_eq!(lifts.get(&0).unwrap(),&vec![None]);
    // Parse all four displayed columns and use the second orientation.
    let receipt=include_str!("2026-12-02-jacobian-f8-execution-receipt.md");
    let raw:Vec<Vec<F>>=receipt.lines().filter(|l|l.starts_with("ambient_column_0=")||l.starts_with("ambient_column_1="))
        .map(|l|l.split_once("=[").unwrap().1.strip_suffix(']').unwrap().split(',').map(|s|s.trim().parse::<F>().unwrap()).collect()).collect();
    assert_eq!(raw.len(),4);assert!(raw.iter().all(|v|v.len()==45&&v.iter().all(|&a|a<8)));
    let a:[F;45]=std::array::from_fn(|i|e[raw[2][i] as usize]);
    let b:[F;45]=std::array::from_fn(|i|e[raw[3][i] as usize]);
    let ab:[F;45]=std::array::from_fn(|i|a[i]^b[i]);
    let cols=[a,b,ab];
    assert!(cols.iter().all(|v|v.iter().any(|&x|x!=0)));
    println!("field_poly={POLY:#x} embedding_t={t} E_points={} triple_image={}",points.len(),lifts.len());
    // Fixed predictions: r codes 6,3,5 -> B,A,A+B respectively.
    for (code,label) in [(6usize,1usize),(3,0),(5,2)] {
        let r=e[code];assert_eq!(h(r),0);
        let mut selected=std::collections::BTreeSet::new();
        let mut zeros=[0usize;3];let mut poles=0;let mut no_lift=0;
        let mut no_as=0;let mut branch=0;
        // Exclude all four AS branch fibers (infinity not enumerated).
        'scan:for u in 0..Q {
            if h(u)==0 {branch+=1;println!("r={code} branch u={u}");continue;}
            let rhs=u^div(u,h(u))^1;
            let vs=&as_roots[usize::from(rhs)];
            if vs.is_empty(){no_as+=1;println!("r={code} no_as u={u}");}
            for &v in vs {
                assert_eq!(sq(v)^v,rhs);
                let x=f(r,u,v);let y=neg(f(pow(r,4),u,v));
                let Some(ys)=lifts.get(&idx(y)) else {
                    no_lift+=1;println!("r={code} no_lift u={u} v={v}");continue;
                };
                for &yp in ys {
                    let xp=add(x,c(yp));
                    assert!(on(xp)&&on(yp));
                    assert_eq!(triple(yp),y);
                    assert_eq!(add(xp,neg(c(yp))),x);
                    if !regular(xp)||!regular(yp) {
                        poles+=1;println!("r={code} pole u={u} v={v} X={xp:?} Y={yp:?}");continue;
                    }
                    assert!(selected.insert((u,v,idx(yp))));
                    let vals:[F;3]=std::array::from_fn(|j|eval(&cols[j],xp,yp));
                    assert_eq!(vals[0]^vals[1],vals[2]);
                    for j in 0..3 {if vals[j]==0 {zeros[j]+=1;}}
                    println!("r={code} sample={} u={u} v={v} X={xp:?} Y={yp:?} values={vals:?}",selected.len());
                    if selected.len()==N {break 'scan;}
                }
            }
        }
        println!("r={code} accepted={} zeros={zeros:?} pole={poles} no_lift={no_lift} no_as={no_as} finite_branch_skips={branch}",selected.len());
        assert_eq!(selected.len(),N);
        assert_eq!(no_lift,0);
        assert_eq!(zeros[label],N);
        for (j,&n) in zeros.iter().enumerate(){if j!=label{assert!(n<N,"wrong column survived");}}
    }
    println!("PASS: 813 regular lifts, three predicted archive columns and six wrong-column controls; dimension-two only");
}
