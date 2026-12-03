//! Standalone deterministic small controls; not the frozen carry instrument.
//! Build: rustc +1.90.0 --edition=2021 -O -C overflow-checks=yes -D warnings --test controls.rs
type Edge = (usize, usize);
#[derive(Debug, PartialEq, Eq)]
struct Refused;
#[derive(Default)]
struct Meter { used: u64, cap: u64 }
impl Meter {
    fn charge(&mut self, n: u64) -> Result<(), Refused> {
        if n > self.cap - self.used { return Err(Refused); }
        self.used += n; Ok(())
    }
}
// Linear endpoint lookup deliberately used only for small controls. Every
// comparison is charged; no constant-time dictionary assumption.
fn locate(xs: &[usize], x: usize, m: &mut Meter) -> Result<Option<usize>, Refused> {
    for (i, &v) in xs.iter().enumerate() {
        m.charge(1)?;
        if v == x { return Ok(Some(i)); }
    }
    Ok(None)
}
fn intern(xs: &mut Vec<usize>, x: usize, m: &mut Meter) -> Result<usize, Refused> {
    if let Some(i) = locate(xs, x, m)? { return Ok(i); }
    m.charge(1)?;
    xs.push(x); Ok(xs.len() - 1)
}
#[derive(Debug, PartialEq, Eq)]
struct Output { a: Vec<usize>, r: Vec<usize>, bits: Vec<Vec<u64>>, setup: u64, kernel: u64 }
fn compressed(b: &[Edge], n: &[Edge], c: &[Edge], m: &mut Meter) -> Result<Output, Refused> {
    // Input supports are unique and already restricted to ONE SCC.
    // This is a small-control assembly, not a qualified production allocator.
    let start = m.used;
    let (mut aa, mut jj, mut hh, mut rr) = (vec![], vec![], vec![], vec![]);
    let (mut bb, mut nn, mut cc) = (vec![], vec![], vec![]);
    for &(a,j) in b {
        m.charge(1)?;
        let ai = intern(&mut aa,a,m)?;
        let ji = intern(&mut jj,j,m)?;
        m.charge(1)?; bb.push((ai,ji));
    }
    for &(h,r) in c {
        m.charge(1)?;
        let hi = intern(&mut hh,h,m)?;
        let ri = intern(&mut rr,r,m)?;
        m.charge(1)?; cc.push((hi,ri));
    }
    for &(j,h) in n {
        m.charge(1)?;
        if let (Some(ji),Some(hi)) = (locate(&jj,j,m)?,locate(&hh,h,m)?) {
            m.charge(1)?; nn.push((ji,hi));
        }
    }
    let setup = m.used - start;
    let l = rr.len().div_ceil(64);
    if aa.is_empty() || rr.is_empty() {
        return Ok(Output { a: aa, r: rr, bits: vec![], setup, kernel: 0 });
    }
    // Bound local fixture dimensions before allocating bitsets.
    assert!(aa.len() <= 130 && rr.len() <= 130 && jj.len() <= 130 && hh.len() <= 130);
    let kstart = m.used;
    m.charge(((hh.len()+jj.len()+aa.len())*l) as u64)?;
    let mut cv = vec![vec![0u64;l];hh.len()];
    let mut dv = vec![vec![0u64;l];jj.len()];
    let mut ov = vec![vec![0u64;l];aa.len()];
    for &(h,r) in &cc {
        m.charge(1)?; m.charge(1)?;
        cv[h][r/64] |= 1u64 << (r%64);
    }
    for &(j,h) in &nn {
        m.charge(1)?;
        for w in 0..l { m.charge(1)?; dv[j][w] ^= cv[h][w]; }
    }
    for &(a,j) in &bb {
        m.charge(1)?;
        for w in 0..l { m.charge(1)?; ov[a][w] ^= dv[j][w]; }
    }
    let kernel = m.used-kstart;
    assert_eq!(kernel, ((hh.len()+jj.len()+aa.len())*l+2*cc.len()+nn.len()+bb.len()+(nn.len()+bb.len())*l) as u64);
    Ok(Output { a: aa, r: rr, bits: ov, setup, kernel })
}
fn bit(o: &Output,a:usize,r:usize)->u8 {
    match (o.a.iter().position(|&x|x==a),o.r.iter().position(|&x|x==r)) {
        (Some(i),Some(j)) => ((o.bits[i][j/64]>>(j%64))&1) as u8,
        _ => 0
    }
}
fn transpose(e: &[Edge])->Vec<Edge> { e.iter().map(|&(u,v)|(v,u)).collect() }
fn compare(b:&[Edge],n:&[Edge],c:&[Edge],core:usize) {
    let mut m=Meter{used:0,cap:20_000_000};
    let o=compressed(b,n,c,&mut m).unwrap();
    let mut mt=Meter{used:0,cap:20_000_000};
    let ot=compressed(&transpose(c),&transpose(n),&transpose(b),&mut mt).unwrap();
    for a in 0..core { for r in 0..core {
        // Independent literal path enumeration: each valid path contributes four.
        let mut want=0u8;
        for &(x,j) in b { for &(k,h) in n { for &(i,y) in c {
            if x==a && j==k && h==i && y==r { want=(want+4)%8; }
        }}}
        assert_eq!(4*bit(&o,a,r),want);
        assert_eq!(4*bit(&ot,r,a),want);
    }}
    let mut exact=Meter{used:0,cap:m.used};
    assert_eq!(compressed(b,n,c,&mut exact).unwrap(),o);
    assert_eq!(exact.used,m.used);
    if m.used>0 {
        let mut below=Meter{used:0,cap:m.used-1};
        assert_eq!(compressed(b,n,c,&mut below),Err(Refused));
        assert!(below.used<=below.cap);
    }
}
fn support(mask:usize)->Vec<Edge> {
    (0..4).filter(|&i|mask&(1<<i)!=0).map(|i|(i/2,i%2)).collect()
}
#[test]
fn exhaustive_binary_two_by_two() {
    for b in 0..16 { for n in 0..16 { for c in 0..16 {
        compare(&support(b),&support(n),&support(c),2);
    }}}
}
#[test]
fn word_boundary_and_filtered_edges() {
    // 65 compressed destinations; second machine word must be used.
    let c:Vec<Edge>=(0..65).map(|r|(0,r)).collect();
    compare(&[(0,0),(1,1)],&[(0,0),(1,0),(2,0),(0,3)],&c,65);
}
fn slack(x:u8,du:u8,dv:u8)->i32 {
    x.trailing_zeros() as i32 + i32::from(dv)-i32::from(du)-i32::from(dv>0)
}
fn correction(a:&[Vec<u8>])->[u8;3] {
    let (mut s,mut m,mut p)=(0u8,0u8,0u8);
    for i in 0..a.len() {
        let d=a[i][i]; assert_eq!(d%2,0);
        s=(s+d)%8;
        if d%4==2 { m=(m+1)%4; }
        for j in i+1..a.len() {
            let x=(a[i][j]*a[j][i])%8;
            assert!(x==0||x==4); p^=u8::from(x==4);
        }
    }
    let pairs=u8::from(m==2||m==3);
    [1,(8-s)%8,4*(pairs^p)]
}
// Independent determinant polynomial by permutation expansion in Z/8[t].
fn determinant(a:&[Vec<u8>])->Vec<u8> {
    fn rec(a:&[Vec<u8>], cols:&mut Vec<usize>,used:&mut [bool],out:&mut [u8]) {
        let n=a.len(); let i=cols.len();
        if i==n {
            let inversions=(0..n).map(|u| (u+1..n).filter(|&v|cols[u]>cols[v]).count()).sum::<usize>();
            let mut q=vec![0u8;n+1];q[0]=1;
            for (u,&v) in cols.iter().enumerate() {
                let old=q.clone();
                for k in 0..=n {
                    q[k]=((if u==v {old[k]} else {0}) + if k>0 { (8-a[u][v])*old[k-1]%8 } else {0})%8;
                }
            }
            for k in 0..=n {out[k]=(out[k]+if inversions%2==0 {q[k]} else {(8-q[k])%8})%8;}
            return;
        }
        for j in 0..n {if !used[j] {used[j]=true;cols.push(j);rec(a,cols,used,out);cols.pop();used[j]=false;}}
    }
    let mut out=vec![0;a.len()+1];
    rec(a,&mut vec![],&mut vec![false;a.len()],&mut out);out
}
#[test]
fn exhaustive_weighted_noncore_two_by_two() {
    for du in 1..=2u8 { for dv in 1..=2u8 {
        for x in 0..4096usize {
            let a=vec![vec![(x&7)as u8,((x>>3)&7)as u8],vec![((x>>6)&7)as u8,((x>>9)&7)as u8]];
            let d=[du,dv];
            if (0..2).any(|i|(0..2).any(|j|a[i][j]!=0&&slack(a[i][j],d[i],d[j])<0)){continue;}
            assert_eq!(determinant(&a),correction(&a).to_vec());
        }
    }}
}
#[test]
fn higher_degree_vanishes_and_mod_four_counter_wraps() {
    let a=vec![vec![2,1,0,0],vec![4,6,0,0],vec![0,0,2,0],vec![0,0,0,2]];
    let expected=correction(&a);
    let p=determinant(&a);
    assert_eq!(&p[..3],&expected);
    assert_eq!(&p[3..],&[0,0]);
}

#[test]
fn weighted_three_edge_slack_filter() {
    // No assumption on odd unit beyond the frozen local slack inequality.
    for j in 1..=2u8 { for h in 1..=2u8 {
        for b in 1..8u8 { for n in 1..8u8 { for c in 1..8u8 {
            let sl=[slack(b,0,j),slack(n,j,h),slack(c,h,0)];
            if sl.iter().any(|&x|x<0) {continue;}
            let direct=((u16::from(b)*u16::from(n)*u16::from(c))%8) as u8;
            assert_eq!(direct,if sl==[0,0,0]{4}else{0});
        }}}
    }}
}
type Coord=[i32;2];
fn exponent(u:Coord,v:Coord)->Coord { [2*v[0]-u[0],2*v[1]-u[1]] }
fn lookup(poly:&[(Coord,u8)], e:Coord, m:&mut Meter)->Result<u8,Refused> {
    // A negative exponent is absent, and not converted to unsigned.
    m.charge(1)?;
    if e.iter().any(|&x|x<0) {return Ok(0);}
    for &(key,x) in poly {m.charge(1)?;if key==e {return Ok(x);}}
    Ok(0)
}
fn reciprocal(u:Coord,v:Coord,du:u8,dv:u8,x:u8,poly:&[(Coord,u8)],m:&mut Meter)->Result<u8,Refused> {
    m.charge(1)?;
    let s=slack(x,du,dv);
    assert!(s>=0 && du>0 && dv>0);
    if s>0 {return Ok(0);}
    m.charge(1)?;
    let y=lookup(poly,exponent(v,u),m)?;
    if y==0 {return Ok(0);}
    m.charge(1)?;
    let t=slack(y,dv,du);
    assert!(t>=0);
    let product=x*y%8;
    assert_eq!(product,if t==0 {4}else{0});
    Ok(u8::from(product==4))
}
#[test]
fn translated_fixed_axis_reverse_lookup() {
    // Deficiencies of u=(1,4), v=(2,4) are 2,1. Translating
    // the first coordinate by multiples of four preserves both
    // deficiencies and the coefficient lattice at precision three.
    for shift in [0,4,8] {
        let u=[1+shift,4];let v=[2+shift,4];
        let poly=[(exponent(u,v),4),(exponent(v,u),3)];
        let mut m=Meter{used:0,cap:20_000_000};
        assert_eq!(reciprocal(u,v,2,1,4,&poly,&mut m).unwrap(),1);
        let mut exact=Meter{used:0,cap:m.used};
        assert_eq!(reciprocal(u,v,2,1,4,&poly,&mut exact).unwrap(),1);
        let mut below=Meter{used:0,cap:m.used-1};
        assert_eq!(reciprocal(u,v,2,1,4,&poly,&mut below),Err(Refused));
        let mut m=Meter{used:0,cap:20_000_000};
        assert_eq!(reciprocal(v,u,1,2,3,&poly,&mut m).unwrap(),1);
    }
    let mut m=Meter{used:0,cap:20_000_000};
    // Equal deficiency one: coefficient valuation one would be
    // necessary for slack zero, but the negative reverse exponent
    // is absent irrespective of the forward coefficient.
    assert_eq!(reciprocal([2,4],[6,4],1,1,2,&[([10,4],2)],&mut m).unwrap(),0);
}
