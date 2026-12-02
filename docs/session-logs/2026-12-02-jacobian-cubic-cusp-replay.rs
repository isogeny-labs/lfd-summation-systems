//! Frozen dimension-two origin and cubic cusp jets, not a genus-130 Jacobian verdict.
//! Input: exact archived #270 receipt, checked by the workflow before compilation.
//! Deterministic enumeration, no random seeds. Independent formal series over F2.
const RECEIPT: &str = include_str!("2026-12-02-jacobian-f8-execution-receipt.md");
const N: usize = 9;
const MASK: u16 = (1 << N) - 1;
type Jet = [u8; 6]; // 1,U,V,U^2,UV,V^2
fn smul(a:u16,b:u16)->u16 {
    let mut out=0;
    for i in 0..N { if (b>>i)&1 != 0 { out ^= a<<i; } }
    out & MASK
}
fn spow(a:u16,k:usize)->u16 {
    (0..k).fold(1,|v,_|smul(v,a))
}
fn shift(a:u16,k:usize)->u16 { if k>=N {0} else {(a<<k)&MASK} }
fn residual(a:u16)->u16 { smul(smul(a,a),a^3) ^ (1<<6) }
fn unit_x()->u16 {
    // Solve A^2(A+1+u)=u^6 coefficient by coefficient, without using the
    // hand-derived truncated expansions. Constant A(0)=1.
    let mut a=1;
    for n in 1..N {
        let options=[a,a^(1<<n)];
        let valid:Vec<_>=options.into_iter().filter(|&v| residual(v)&((1<<(n+1))-1)==0).collect();
        assert_eq!(valid.len(),1,"formal coefficient at degree {n}");
        a=valid[0];
    }
    assert_eq!(residual(a),0);
    a
}
fn sinv(a:u16)->u16 {
    assert_eq!(a&1,1);
    let mut b=1;
    for n in 1..N { if smul(a,b)&(1<<n)!=0 { b^=1<<n; } }
    assert_eq!(smul(a,b),1);
    b
}
fn field_mul(a:u8,b:u8)->u8 {
    let mut prod=0u8;
    for i in 0..3 { if (b>>i)&1!=0 {prod ^= a<<i;} }
    for i in (3..=4).rev() { if (prod>>i)&1!=0 {prod ^= 0b1101<<(i-3);} }
    prod
}
fn sq(a:u8)->u8 {field_mul(a,a)}
fn inv(a:u8)->u8 {
    assert_ne!(a,0);
    (1..8).find(|&b| field_mul(a,b)==1).unwrap()
}
fn sqrt(a:u8)->u8 {sq(sq(a))}
fn parse_bases()->[[[u8;45];5];2] {
    let mut out=[[[0;45];5];2];
    let mut count=0;
    for line in RECEIPT.lines().filter(|l|l.starts_with("ambient_column_")) {
        let (label,values)=line.split_once('=').unwrap();
        assert_eq!(label,format!("ambient_column_{}",count%5));
        assert!(count<10);
        let entries:Vec<u8>=values.strip_prefix('[').unwrap().strip_suffix(']').unwrap()
            .split(',').map(|s|s.trim().parse::<u8>().unwrap()).collect();
        assert_eq!(entries.len(),45);
        assert!(entries.iter().all(|&x|x<8));
        out[count/5][count%5].copy_from_slice(&entries);
        count+=1;
    }
    assert_eq!(count,10);
    out // M orientation first; inverse orientation second, per archived order.
}
fn formal_jet(a:&[u8;45],x:&[u16;3],y:&[u16;15])->Jet {
    let degrees=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)];
    let mut result=[0;6];
    for (k,(p,q)) in degrees.into_iter().enumerate() {
        for i in 0..3 { for j in 0..15 {
            if (x[i]>>p)&1!=0 && (y[j]>>q)&1!=0 {result[k]^=a[15*i+j];}
        }}
    }
    result
}
// Independent tensor expansion of the homogeneous cubic, in U^3,U^2 V,UV^2,V^3 order.
fn cubic(a:&[u8;45],x:&[u16;3],y:&[u16;15])->[u8;4] {
    let mut out=[0;4];
    for (k,(p,q)) in [(3,0),(2,1),(1,2),(0,3)].into_iter().enumerate() {
        for i in 0..3 { for j in 0..15 {
            if (x[i]>>p)&1!=0 && (y[j]>>q)&1!=0 {out[k]^=a[15*i+j];}
        }}
    }
    out
}
fn on_tangent(c:[u8;4],r:u8)->u8 {
    c.into_iter().fold(0,|v,a|field_mul(v,r)^a)
}
fn symbolic_jet(a:&[u8;45])->Jet {
    [a[22],a[22]^a[37],a[22]^a[28],a[7],
     a[22]^a[28]^a[37]^a[43],a[22]^a[21]]
}
fn mult(j:Jet)->usize {
    if j[0]!=0 {0} else if j[1]!=0||j[2]!=0 {1}
    else if j[3]!=0||j[4]!=0||j[5]!=0 {2} else {3}
}
fn main() {
    let a=unit_x();
    let ai=sinv(a);
    let x=[1<<2,a, (1<<1)^shift(ai,4)];
    let mut y=[0;15];
    for (k,slot) in y.iter_mut().take(8).enumerate() {
        *slot=shift(spow(a,k),14-2*k);
    }
    for k in 0..6 { y[8+k]=shift(spow(a,k+1),11-2*k); }
    y[14]=shift(1,13)^shift(ai,16); // normalized z = u^13+u^16/A
    println!("A={a:09b} A_inverse={ai:09b} axis_x={x:?} axis_y={y:?}");
    let bases=parse_bases();
    let mut counts=[[0;4];2];
    let mut rejected_pole_drop=0;
    let mut slopes=[[0;3];2];
    let mut tangent_pass=[0;2];
    let mut restrictions=[[0;3];2];
    let mut cubic_compares=0;
    for o in 0..2 {
        let mut double_count=0;
        for id in 1..32 {
            let mut c=[0;45];
            for k in 0..5 { if id&(1<<k)!=0 {
                for (v,b) in c.iter_mut().zip(bases[o][k]) {*v^=b;}
            }}
            assert!(c.iter().any(|&v|v!=0));
            let f=formal_jet(&c,&x,&y);
            assert_eq!(f,symbolic_jet(&c),"orientation={o} id={id}");
            let order=mult(f);
            counts[o][order]+=1;
            // Negative control: omit every basis function having a pole at
            // either origin, leaving only 1 tensor 1. Its normalized jet is zero.
            let mut dropped=[0;45];
            dropped[0]=c[0];
            let bad=formal_jet(&dropped,&x,&y);
            assert_eq!(bad,[0;6]);
            assert_ne!(bad,f,"pole dropping control orientation={o} id={id}");
            rejected_pole_drop+=1;
            println!("orientation={o} id={id} jet={f:?} order={order}");
            if order==2 {
                assert_eq!(f[4],0);
                assert_ne!(f[3],0);
                assert_ne!(f[5],0);
                let slope=sqrt(field_mul(f[5],inv(f[3])));
                assert_eq!(field_mul(f[3],sq(slope)),f[5]);
                let rsq=sq(slope);
                let invariant=field_mul(slope,rsq)==rsq^1; // transported line action
                assert_eq!(invariant,o==1);
                assert!(id>=1 && id<=3);
                for i in [22,28,37,43,27] { assert_eq!(c[i],0); }
                let h=cubic(&c,&x,&y);
                let expected=[0,c[7]^c[13],c[21]^c[36],0];
                assert_eq!(h,expected,"cubic orientation={o} id={id}");
                cubic_compares+=4;
                let k=on_tangent(h,slope);
                assert_ne!(k,0);
                restrictions[o][double_count]=k;
                // Matched tangent-preserving zero-cubic control W^2 + V^5:
                // in (U,V), W=U+rV, its cubic is identically zero.
                let bad_cubic=[0;4];
                assert_eq!(on_tangent(bad_cubic,slope),0);
                assert_ne!(on_tangent(bad_cubic,slope),k);
                println!("orientation={o} id={id} cubic={h:?} tangent_restriction={k} zero_cubic_control=0");
                slopes[o][double_count]=slope;
                double_count+=1;
                tangent_pass[o]+=usize::from(invariant);
                println!("orientation={o} id={id} slope={slope} invariant={invariant}");
            }
        }
        assert_eq!(double_count,3);
    }
    assert_eq!(counts,[[16,12,3,0];2]);
    assert_eq!(slopes,[[3,5,6],[4,2,7]]);
    assert_eq!(tangent_pass,[0,3]);
    assert_eq!(rejected_pole_drop,62);
    println!("counts={counts:?} slopes={slopes:?} tangent_pass={tangent_pass:?} pole_drop_rejected={rejected_pole_drop}");
    assert_eq!(restrictions,[[6,3,5],[3,6,5]]);
    assert_eq!(cubic_compares,24);
    println!("cubic_restrictions={restrictions:?} cubic_compares={cubic_compares}");
    println!("PASS: frozen cubic cusp replay (not a genus-130 Jacobian verdict)");
}
