// LFD-ECC2K130-JACOBIAN: exact small-control replay, NOT YET COMPILED.
// Frozen source #346 cef7362d1c45eb0834e1dde871d83021d2d3d6c4,
// #353 3e011a318929a95f78d740a58cd8bf58fcd7efe2.
// rustc +1.85.1 --edition=2021 -D warnings -C overflow-checks=yes -O FILE -o /tmp/jac-map
// timeout 120s /tmp/jac-map
// No RNG, no target-size claim. All polynomial coefficients are in F8.
type P = Vec<u8>;
fn mul(mut a:u8,mut b:u8)->u8 {
    let mut c=0;
    while b!=0 { if b&1!=0 {c^=a;} b>>=1; a<<=1; if a&8!=0 {a^=13;} }
    c
}
fn pow(a:u8,n:usize)->u8 {(0..n).fold(1,|v,_|mul(v,a))}
fn div(a:u8,b:u8)->u8 {assert_ne!(b,0);mul(a,pow(b,6))}
fn trim(mut p:P)->P {while p.last()==Some(&0){p.pop();} p}
fn add(a:&[u8],b:&[u8])->P {
    let mut p=vec![0;a.len().max(b.len())];
    for (i,&c) in a.iter().enumerate(){p[i]^=c;}
    for (i,&c) in b.iter().enumerate(){p[i]^=c;}
    trim(p)
}
fn prod(a:&[u8],b:&[u8])->P {
    if a.is_empty()||b.is_empty(){return vec![];}
    let mut p=vec![0;a.len()+b.len()-1];
    for (i,&x) in a.iter().enumerate(){for (j,&y) in b.iter().enumerate(){p[i+j]^=mul(x,y);}}
    trim(p)
}
fn sq(a:&[u8])->P {prod(a,a)}
fn scale(a:&[u8],k:u8)->P {trim(a.iter().map(|&x|mul(x,k)).collect())}
fn lin(a:u8)->P {vec![a,1]}
fn eval(p:&[u8],a:u8)->u8 {p.iter().rev().fold(0,|v,&x|mul(v,a)^x)}
// Synthetic division by u+a, only when a root. No zero-polynomial calls.
fn ord(p:&[u8],a:u8)->i32 {
    assert!(!p.is_empty());
    let mut p=p.to_vec(); let mut n=0;
    while p.len()>1 && eval(&p,a)==0 {
        let mut q=vec![0;p.len()-1];
        let last=q.len()-1; q[last]=p[p.len()-1];
        for i in (0..last).rev(){q[i]=p[i+1]^mul(a,q[i+1]);}
        assert_eq!(prod(&q,&lin(a)),p); p=q;n+=1;
    }
    n
}
fn derivative(p:&[u8])->P {
    trim(p.iter().enumerate().skip(1).map(|(i,&v)|if i%2==1{v}else{0}).collect())
}
fn degree(p:&[u8])->i32 {assert!(!p.is_empty());p.len() as i32-1}
// R=N/D, G=M/B. F=H/h. Multiply identity by N D B^2 h.
fn residual(n:&[u8],d:&[u8],m:&[u8],b:&[u8],h:&[u8])->P {
    let hnum=add(&prod(&[1,1],h),&[0,1]);
    let nd=prod(n,d); let b2=sq(b);
    let t1=prod(&prod(&add(&sq(n),&sq(d)),&b2),h);
    let t2=prod(&prod(&add(&sq(m),&prod(m,b)),&nd),h);
    let t3=prod(&prod(&hnum,&nd),&b2);
    add(&add(&t1,&t2),&t3)
}
fn main(){
    let h=vec![1,1,0,1]; let roots=[6u8,3,5]; // r=t^-1, r^2, r^4
    assert_eq!(prod(&prod(&lin(6),&lin(3)),&lin(5)),h);
    for x in 1..8 {assert_eq!(mul(x,pow(x,6)),1);}
    let mut accepted=Vec::new(); let mut wrong=Vec::new();
    let mut infinity_simple=0; let mut infinity_double=0;
    let mut rejected=0; let mut mutated=0;
    for &a in &roots {
        // Degree-two simple residue gate h'(a)^2 != a.
        assert_ne!(pow(eval(&derivative(&h),a),2),a);
        for &b in &roots {
            if a==b{continue;}
            let c=*roots.iter().find(|&&x|x!=a&&x!=b).unwrap();
            // Both doubles finite, infinity simple: residue at c.
            if pow(c^a,3)==mul(c,c^b){infinity_simple+=1;}
            // Infinity double: necessary coefficients from simple residues.
            let k1=div(a,mul(pow(a^b,3),pow(a^c,2)));
            let k2=div(pow(c^a,2),mul(c,c^b));
            if k1!=k2{rejected+=1;continue;}
            infinity_double+=1;
            assert_eq!(b,pow(a,2)); assert_eq!(c,pow(a,4));
            assert_eq!(k1,pow(a,6));
            let d=lin(a); let bb=lin(b);
            let n=scale(&prod(&sq(&bb),&lin(c)),k1);
            let m=add(&prod(&[a,pow(a,3)],&bb),&[b]);
            assert!(residual(&n,&d,&m,&bb,&h).is_empty());
            // Matched wrong constant and wrong leading coefficient.
            assert!(!residual(&n,&d,&add(&m,&scale(&bb,a)),&bb,&h).is_empty());
            assert!(!residual(&scale(&n,a),&d,&m,&bb,&h).is_empty());
            mutated+=2;
            // At four AS poles, quotient valuations double upstairs.
            let mut vr=Vec::new(); let mut vg=Vec::new();
            for x in [a,b,c] {
                vr.push(2*(ord(&n,x)-ord(&d,x)));
                vg.push(2*(ord(&m,x)-ord(&bb,x)));
            }
            vr.push(2*(degree(&d)-degree(&n)));
            vg.push(2*(degree(&bb)-degree(&m)));
            assert_eq!(vr,[-2,4,2,-4]);
            assert!(vg[0]>=0&&vg[2]>=0);
            assert_eq!(vg[1],-2); assert_eq!(vg[3],-2);
            // v has valuation -1; no equal-order cancellation in Z=v+G.
            let vz:Vec<i32>=vg.iter().map(|&v|v.min(-1)).collect();
            assert_eq!(vz,[-1,-2,-1,-2]);
            // Pullback origin parameter 1/(Z+1/R), or Y+1=RZ at T.
            assert_eq!([-vz[0],vr[1]+vz[1],vr[2]+vz[2],-vz[3]],[1,2,1,2]);
            // Differential identity dR/R=(a+c)/((u+a)(u+c)).
            let deriv_num=add(&prod(&derivative(&n),&d),&prod(&n,&derivative(&d)));
            assert_eq!(prod(&deriv_num,&prod(&lin(a),&lin(c))),scale(&prod(&n,&d),a^c));
            // w=1/v at infinity: leading origin coefficient inverse(a^3).
            let l=div(1,pow(a,3)); let l2=pow(l,2); let l4=pow(l,4);
            let s=div(l^l4,l4); let sw=div(l^l2,l2);
            assert_eq!(s,pow(a,6)); assert_eq!(sw,a);
            accepted.push((a,s)); wrong.push(sw);
            println!("r={a} slope={s} wrong_order={sw} ord_R={vr:?} ord_Z={vz:?}");
        }
    }
    assert_eq!(infinity_simple,0);
    assert_eq!(infinity_double,3);assert_eq!(rejected,3);assert_eq!(mutated,6);
    assert_eq!(accepted,[(6,2),(3,4),(5,7)]); assert_eq!(wrong,[6,3,5]);
    assert!(accepted.iter().all(|(_,s)|!wrong.contains(s)));
    println!("PASS exact rational identities 3; wrong identity mutations 6; double-double orientations 6+6; degree-two residue gates 3; exceptional charts 12; slopes 3+3");
}
