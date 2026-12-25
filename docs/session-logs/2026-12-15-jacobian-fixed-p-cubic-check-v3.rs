// Deterministic small fixed-P cubic pair qualification; direct and affine arms.
// Rust 1.85.1, no dependencies, no target-degree table enumeration.
// V3: exact wide products, width regression, independent trial-division controls.
// V2 degree-19 treatments and all direct/affine assertions are unchanged.
fn deg(x:u32)->i32 { 31-x.leading_zeros() as i32 }
fn rem(mut a:u32,b:u32)->u32 { assert!(b!=0); while a!=0 && deg(a)>=deg(b) { a^=b<<(deg(a)-deg(b)); } a }
fn divrem(mut a:u32,b:u32)->(u32,u32) { assert!(b!=0); let mut q=0; while a!=0 && deg(a)>=deg(b) { let s=deg(a)-deg(b); q^=1<<s; a^=b<<s; } (q,a) }
fn mul_wide(a:u32,mut b:u32)->u64 {
    let mut a=u64::from(a);let mut c=0u64;
    while b!=0 {if b&1!=0 {c^=a;} b>>=1; a<<=1;} c
}
fn mul(a:u32,b:u32)->u32 {u32::try_from(mul_wide(a,b)).expect("nonmodular product fits table word")}
fn rem_wide(mut a:u64,b:u32)->u32 {
    assert_ne!(b,0);
    while a!=0 && 63-a.leading_zeros() as i32>=deg(b) {
        a^=u64::from(b)<<(63-a.leading_zeros() as i32-deg(b));
    }
    u32::try_from(a).expect("reduced remainder fits u32")
}
fn gcd(mut a:u32,mut b:u32)->u32 {while b!=0 {let c=rem(a,b);a=b;b=c;}a}
fn irreducible(p:u32)->bool { let n=deg(p); if n<1 {return false;} let mut x=rem(2,p); for i in 1..=n {x=fm(x,x,p); if i<=n/2 && gcd(x^rem(2,p),p)!=1{return false;}} x==rem(2,p) }
fn fm(a:u32,b:u32,p:u32)->u32{rem_wide(mul_wide(a,b),p)}
// Independent monic-divisor trial test (no Frobenius or wide product).
fn trial_irreducible(p:u32)->bool {
    let n=deg(p); if n<1{return false;}
    for d in 1..=n/2 {for q in (1u32<<d)..(1u32<<(d+1)){
        if rem(p,q)==0{return false;}
    }}
    true
}
fn width_controls(){
    assert_eq!(mul_wide(1<<16,1<<16),1u64<<32);
    let mut exhaustive=0u64;
    for d in 1..=9 {for p in (1u32<<d)..(1u32<<(d+1)){
        assert_eq!(irreducible(p),trial_irreducible(p),"small control {p:#x}");
        exhaustive+=1;
    }}
    for d in 16..=19 {
        let positive=((1u32<<d)..(1u32<<(d+1))).find(|&p|trial_irreducible(p)).unwrap();
        let negative=(1u32<<d)|1; // t+1 divides at every degree.
        assert!(irreducible(positive));
        assert!(!trial_irreducible(negative)&&!irreducible(negative));
        // independent t^32 remainder by multiplying by t and reducing each step
        let mut x=1u32;
        for _ in 0..32 { x=rem(x<<1,positive); }
        assert_eq!(fm(1<<16,1<<16,positive),x);
        println!("width degree={d} positive={positive:#x} negative={negative:#x}");
    }
    println!("width exhaustive={exhaustive} high-degree positive/negative pairs=4");
}
fn inert(b:u32,v:u32,e:u32,p:u32,place:u32)->bool{
    let v=rem(v,place);if v==0{return false;}
    // x^3+(B^2+VE)x+VP, no division or h parametrization.
    let b=rem(b,place);let e=rem(e,place);
    let a=fm(b,b,place)^fm(v,e,place);let c=fm(v,rem(p,place),place);
    (0..(1<<deg(place))).all(|x|fm(fm(x,x,place),x,place)^fm(a,x,place)^c!=0)
}
type Mat=[[u32;2];2];
fn mm(a:Mat,b:Mat)->Mat{let mut c=[[0;2];2];for i in 0..2{for j in 0..2{for k in 0..2{c[i][j]^=a[i][k]&b[k][j];}}}c}
fn bit(a:u32,i:u32)->u32{(a>>i)&1}
fn infinity(b:u32,d:u32,v:u32,e:u32,n:u32,m:u32)->bool{
    let r=2*n-m;let s=2*m-n;
    let a=[[bit(b,n),bit(d,s)],[bit(v,r),bit(e,m)]];
    let j=[[bit(b,n-1),bit(d,s-1)],[bit(v,r-1),bit(e,m-1)]];
    let det=a[0][0]&a[1][1]^a[0][1]&a[1][0];assert_eq!(det,0);
    let der=(a[0][0]&j[1][1])^(j[0][0]&a[1][1])^(a[0][1]&j[1][0])^(j[0][1]&a[1][0]);assert_eq!(der,1);
    let ia=[[a[0][0]^1,a[0][1]],[a[1][0],a[1][1]^1]];
    (a[0][0]^a[1][1])==1 && mm(mm(a,j),ia)!=[[0;2];2]
}

const L:u32=0b10010;
const QS:[u32;2]=[11,13];
const N:u32=8;
const M:u32=12;
const R:u32=4;
const S:u32=16;
fn power(mut a:u32,mut k:u32,q:u32)->u32 {
    let mut y=1;while k!=0{if k&1!=0{y=fm(y,a,q);}a=fm(a,a,q);k>>=1;}y
}
fn inv(a:u32,q:u32)->u32{assert_ne!(a,0);power(a,6,q)}
fn trace(a:u32,q:u32)->u32{let x=a^power(a,2,q)^power(a,4,q);assert!(x<=1);x}
fn chi(a:u32)->i32{if a==0{1}else{-1}}
fn direct_sign(b:u32,v:u32,d:u32,e:u32,p:u32,q:u32)->bool{
    let (b,v,d,e,p)=(rem(b,q),rem(v,q),rem(d,q),rem(e,q),rem(p,q));
    if v==0{
        assert_ne!(b,0);assert_ne!(e,0);
        return (0..8).all(|z|fm(z,z,q)^fm(e,z,q)^fm(d,b,q)!=0);
    }
    let a=fm(b,b,q)^fm(v,e,q);
    let c=fm(v,p,q);
    (0..8).filter(|&x|power(x,3,q)^fm(a,x,q)^c==0).count()==1
}
fn sign_bit(b:u32,v:u32,d0:u32,e0:u32,p:u32,h:u32,q:u32)->u32{
    let (b,v,d,e,p)=(rem(b,q),rem(v,q),rem(d0^mul(b,h),q),rem(e0^mul(v,h),q),rem(p,q));
    if v==0{return trace(fm(fm(d,b,q),inv(fm(e,e,q),q),q),q);}
    let vv=fm(v,v,q);
    let a=fm(fm(b,b,q)^fm(v,e,q),inv(vv,q),q);
    let c=fm(p,inv(vv,q),q);
    trace(1^fm(power(a,3,q),inv(fm(c,c,q),q),q),q)
}
fn label(p:u32,v:u32,q:u32)->u32{
    fm(fm(power(rem(p,q),3,q),rem(v,q),q),inv(rem(L,q),q),q)
}
fn particular(p:u32,b:u32,v:u32)->(u32,u32){
    if deg(v)+S as i32>=19{
        let e=(0..(1<<deg(v))).find(|&e|rem(p^mul(b,e),v)==0).unwrap();
        let(d,rr)=divrem(p^mul(b,e),v);assert_eq!(rr,0);(d,e)
    }else{
        let d=(0..(1<<deg(b))).find(|&d|rem(p^mul(v,d),b)==0).unwrap();
        let(e,rr)=divrem(p^mul(v,d),b);assert_eq!(rr,0);(d,e)
    }
}
fn low(b:u32,v:u32,d:u32,e:u32,p:u32)->bool{
    [2,3,7].iter().all(|&q|inert(b,v,e,p,q))&&infinity(b,d,v,e,N,M)
}
#[derive(Default,Debug)]
struct Counts{equal:u64,unequal:u64,deficient:u64,zero_v:u64,repeated_v:u64,groups:u64}
fn affine(p:u32,b:u32,v:u32,delta:i32,c:&mut Counts)->(u64,u64){
    let(d0,e0)=particular(p,b,v);
    assert!(deg(d0)<=S as i32&&deg(e0)<=M as i32);
    let tail=if delta==0{3}else{5};
    let size=1u32<<tail;
    let mut low_count=0;let mut joint_count=0;
    // h = h0 + L*k, choose h0 by its low residue and high jet.
    // L has degree four and zero t^3 coefficient, hence these representatives
    // span the low residue/top-jet quotient without duplication.
    for low_res in 0..16u32{for jet in 0..(if delta==0{4}else{2}){
        let h0=low_res^mul(L,jet<<tail);
        let d=d0^mul(b,h0);let e=e0^mul(v,h0);
        if !low(b,v,d,e,p){continue;}
        c.groups+=1;low_count+=size as u64;
        let mut f=Vec::new();let mut g=Vec::new();let mut actual=0i32;
        for k in 0..size{
            let h=h0^mul(L,k);let d=d0^mul(b,h);let e=e0^mul(v,h);
            assert!(low(b,v,d,e,p));
            assert_eq!(mul(b,e)^mul(v,d),p);
            let a=sign_bit(b,v,d0,e0,p,h,QS[0]);let z=sign_bit(b,v,d0,e0,p,h,QS[1]);
            assert_eq!(a==1,direct_sign(b,v,d,e,p,QS[0]));
            assert_eq!(z==1,direct_sign(b,v,d,e,p,QS[1]));
            f.push(a);g.push(z);actual+=(a==1&&z==1) as i32;
        }
        assert_eq!(f.iter().sum::<u32>(),size/2);assert_eq!(g.iter().sum::<u32>(),size/2);
        if QS.iter().any(|&q|rem(v,q)==0){c.zero_v+=1;}
        if delta==0{
            let same=label(p,v,QS[0])==label(p,v,QS[1]);
            // Compare all polar entries directly, not just radicals.
            let mut equal=true;for x in 0..8{for y in 0..8{
                let px=f[x]^f[y]^f[x^y]^f[0];let py=g[x]^g[y]^g[x^y]^g[0];
                equal &= px==py;
            }}
            assert_eq!(same,equal);
            if same{c.equal+=1;assert!([0,2,4].contains(&actual));}
            else{c.unequal+=1;assert!([1,2,3].contains(&actual));}
            let corr:i32=f.iter().zip(&g).map(|(&x,&y)|chi(x^y)).sum();
            assert_eq!(4*actual,8+corr);
        }else{
            c.deficient+=1;
            let mut w=[0i32;2];let mut tau=0;
            for (i,&q) in QS.iter().enumerate(){
                let l=inv(7,q);tau^=trace(fm(l,rem(h0,q),q),q);
                w[i]=(0..8).map(|h|chi(sign_bit(b,v,d0,e0,p,h,q)^trace(fm(l,h,q),q))).sum();
            }
            assert_eq!(8*actual,64+chi(tau)*w[0]*w[1]);
        }
        joint_count+=actual as u64;
    }}
    // Pointwise low/infinity aggregate independently predicted.
    let predicted=if gcd(v,L)!=1{0}else{
        let count=if fm(rem(v,7),rem(v,7),7)==rem(p,7){3}else{1};
        let v_lead=deg(v)==R as i32-delta;
        match (delta,v_lead){(0,false)=>count*16,(0,true)=>count*8,(1,true)=>count*32,(1,false)=>0,_=>unreachable!()}
    };
    assert_eq!(low_count,predicted);
    (low_count,joint_count)
}
#[test]fn direct_fixed_p_cubic_pairs(){
    // V2 corrects V1's empty deficient low-place stratum (r-1=2).
    // Two degree-19 irreducibles, first for each listed residue/radical arm.
    // Both arms enumerate the complete fixed determinant box.
    width_controls();
    let mut c=Counts::default();
    for (residue,same) in [(1,true),(2,false)]{
        let p=((1<<19)..(1<<20)).find(|&p|rem(p,7)==residue&&
            (label(p,1,QS[0])==label(p,1,QS[1]))==same&&irreducible(p)).unwrap();
        assert!(trial_irreducible(p),"independent divisor control P={p:#x}");
        let(mut total,mut low_total,mut joint_total)=(0u64,0u64,0u64);
        for b in 1..(1<<(N+1)){for v in 1..(1<<(R+1)){
            let delta=(N as i32-deg(b)).min(R as i32-deg(v));
            if delta>1||gcd(b,v)!=1{continue;}
            if (2..v).any(|a|deg(a)>0&&rem(v,mul(a,a))==0){c.repeated_v+=1;}
            let(mut count,mut lo,mut joint)=(0,0,0);
            // Baseline: enumerate actual E; D determined by exact division.
            // No h parameterization, signs evaluated by direct root counts.
            for e in 0..(1<<(M+1)){
                let(d,rr)=divrem(p^mul(b,e),v);
                if rr!=0||deg(d)>S as i32{continue;}
                count+=1;
                if low(b,v,d,e,p){lo+=1;
                    if QS.iter().all(|&q|direct_sign(b,v,d,e,p,q)){joint+=1;}
                }
            }
            assert_eq!(count,1u64<<(9+delta as u32));
            let (al,aj)=affine(p,b,v,delta,&mut c);
            assert_eq!((lo,joint),(al,aj),"P={p:#x} B={b:#x} V={v:#x}");
            total+=count;low_total+=lo;joint_total+=joint;
        }}
        assert_eq!(total,9*(1<<19));assert!(low_total>0&&joint_total>0&&joint_total<low_total);
        println!("P={p:#x} residue={residue} radical_equal_V1={same} total={total} low={low_total} joint={joint_total}");
    }
    assert!(c.equal>0&&c.unequal>0&&c.deficient>0&&c.zero_v>0&&c.repeated_v>0);
    println!("coverage={c:?}");
}
