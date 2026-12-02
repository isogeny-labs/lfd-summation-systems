//! LFD-DEPTH14-INPUT-CERTIFICATE: exact hand-worked small lift controls.
//! Rust harness UNCOMPILED/UNEXECUTED; not depth14 certification.
//! Ring F_p[X,Y]/(X^4-1,Y^4-1), mask=exponent X+4*exponent Y,
//! degree=popcount. x0=X,x1=X^2,y0=Y,y1=Y^2. D=2, lift to D=3.
//! Both original primes, deterministic fixed fixtures, no RNG.
//!
//! A (nonunit): input X-1. G=[X-1,X^2-1]; second follows from
//! X*(X-1)+(X-1). Evaluation X=1 kills all derivations. In degree <=2
//! this map surjects onto the four Y powers, so its kernel has rank 11-4=7.
//! Seven distinct leading masks (1,2,3,5,6,9,10) have triangular witnesses
//! from G (all derived within D2); therefore V2 is exactly this kernel,
//! and it is closed. At D3 the evaluation kernel has rank 15-4=11.
//! Four degree-three leading masks 7,11,13,14 are obtained by multiplying
//! triangular rows of leading masks 3,3,5,6 by y0,y1,y1,y1 respectively.
//! Initial explicit shift span plus V2 has rank 11, is already the D3
//! closure, excludes 1. For the implicit schedule first-divisor order
//! g0 then g1, the five top masks give 20 shifts, 5 h-overlap skips,
//! 4 duplicate non-overlap seeds (3 for g0, 1 for g1), 11 emissions.
//! These span exactly four new directions modulo V2.
//!
//! B (late unit): input XY. At D2 its span has no nonzero low row, so
//! G=[XY] is exact and closed, rank 1. D3 initial shifts plus V2 give
//! exponents (1,1),(2,1),(3,1),(1,2),(1,3), rank 5. A simultaneous
//! full pass shifting every low basis row adds (0,1),(2,2),(2,3),
//! (3,2),(1,0), rank 10. Next adds (0,2),(0,3),(2,0),(3,0), rank 14.
//! Next adds (0,0), rank 15; next pass adds nothing. Every mask except
//! (3,3) present, exact D3, contains 1. A seed-only exclusion would be
//! false even with exact V2. Four shifts, zero skips/duplicates, four
//! emissions. Initial quotient rank 4, final 14.
//! These are HAND calculations using monomial identities/evaluation.
//! They are valid for both primes, not a measured solver speedup.
//!
//! Harness: direct closure begins with original input only, takes low
//! filtered echelon rows (not just low input rows). Explicit and
//! implicit lift start from same W; compare mutual containment of the
//! initial spaces (equivalent to quotient seed spans modulo W) and
//! full fixed points against direct D3. Check triangular cone vs W.
//! Shared dense toy arithmetic isolates scheduling, not independent
//! field arithmetic. Hand results above give independent rank oracle.
//! No actual quotient reducer or forest execution, no full D6/lift.
//! Logical pass cap is a toy negative control, not a resource budget.
//!
//! Sources: startup main 04e5e4cf828361a4d6d4a8288321628d2ae2e56d;
//! AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, CLAUDE
//! 1f4bf62001e214f4724c2d87df2058e98f4c2685, goal_brief
//! 3a3e94b050f1960a7ea721aea729f582f8885dfd; scoped docs/experiments/
//! completion AGENTS and shared daily session log 404. Live ACTIVE
//! released writer, #166/#167/#215 merged, no open same-lead PR before
//! tracking #220 e2dcf8f5890b104d1963d4aadbd73ec91d6a90f8. #220
//! externally merged tracking-only at a7dd0ed19921287bf35d7abade53adbcbc1d1b84;
//! successor base a7dd0ed19921287bf35d7abade53adbcbc1d1b84. No duplicate writer observed in live open PR list.
//! Rank sandwich dbb6a82c022dca578bbb415f4c7898d2b9e0ba94, implicit
//! scheduler 241315dc597512f3bd57ee8c46d0a8b6b563146b, both on main.
//! Requirements 54c43bed76dd00a1d49d2c35ae0073d1a9d60438 both false.
//! Ordered hash pairs matched live identities 18c5d26e9c8dc5046d70235ca4f722ac43fe1a97
//! and c71f73df52ccfeb0c3df1adde933dffcbcb84ce2:
//! 65537 eeac52ef422214ffe21d411fa9b6da488de2b63e20871875dbd94e81cb3d8c38
//! / a58c6c7d982c6f3e1144d8a79223e23aeba34bd965f940ffe8a9182defd0fb24;
//! 163841 e0c4afd72517d56c3b0f78369ce9aaee4a7872b087cdaf383b4c682e5676c170
//! / 44a89923b4cee5ef2a831892a83a24f0df98a325fbcbafbc70ec0bb77efde905.
//! No historical basis bytes recovered. Metadata match only.
//! Workspace AGENTS 3b25afb19de9e68ba40ad16b9ccd93595f1e91d0; index
//! a8b9ddad2e5abc39e3c6ae04df3097d7540188ae no depth14 entry; indexes
//! landed results. No settled certificate result to promote. Exact KB/
//! atlas/workspace search no hit; dedicated MCP unavailable, live LFD used.
//! Run report: GPT-6.2, serving build/effort/run hash unknown; worker
//! controls/cap not exposed, peak one coordinator, no independent review.
//! command -v rustc cargo git gh: git only; git ls-remote DNS failed
//! exit128. Connected GitHub branch, no local checkout. 2 hand controls,
//! 0 Rust tests executed, no RNG/timing/paid compute. 0/2 complete.
//! Next on authorized local machine: record rustc --version --verbose,
//! pin toolchain, run rustc --edition=2021 --test depth14-quotient-lift-controls.rs -o /tmp/depth14-quotient-controls
//! then /tmp/depth14-quotient-controls --test-threads=1 --nocapture.
//! Qualify #204 trace and forest per prior checkpoint, then implement
//! quotient adapter against these unchanged controls. Certify replacement
//! D6 with all derivations/closedness, bind fresh lifts. Preserve caps,
//! no CI or paid compute for this lane. No merge requested.

#[path="depth14-implicit-lift-seeds.rs"]
mod seeds;
type Row=[u32;16];
const VARS:[usize;4]=[1,2,4,8];
fn order()->Vec<usize>{
    let mut a:Vec<usize>=(0..16).collect();
    a.sort_by_key(|m|(m.count_ones(),*m));a.reverse();a
}
fn lead(r:&Row)->Option<usize>{order().into_iter().find(|&i|r[i]!=0)}
fn mul(a:u32,b:u32,p:u32)->u32{((a as u64*b as u64)%p as u64) as u32}
fn pow(mut a:u32,mut e:u32,p:u32)->u32{
    let mut z=1;while e>0{if e&1!=0{z=mul(z,a,p)}a=mul(a,a,p);e>>=1;}z
}
fn shift(r:&Row,h:usize)->Row{
    assert!(h<16);let mut z=[0;16];
    for m in 0..16{let t=((m%4+h%4)%4)+4*((m/4+h/4)%4);z[t]=r[m];}z
}
fn mono(m:usize)->Row{let mut r=[0;16];r[m]=1;r}
#[derive(Clone)]
struct Space{p:u32,d:u32,rows:[Option<Row>;16]}
impl Space{
    fn new(p:u32,d:u32)->Self{Self{p,d,rows:[None;16]}}
    fn remainder(&self,mut r:Row)->Row{
        for m in order(){if let Some(g)=self.rows[m]{
            let a=r[m];for j in 0..16{r[j]=(r[j]+self.p-mul(a,g[j],self.p))%self.p;}
        }}r
    }
    fn insert(&mut self,r:Row)->bool{
        assert!(r.iter().all(|&c|c<self.p));
        assert!(lead(&r).map_or(true,|m|m.count_ones()<=self.d));
        let mut r=self.remainder(r);if let Some(m)=lead(&r){
            let inv=pow(r[m],self.p-2,self.p);
            for c in &mut r{*c=mul(*c,inv,self.p);}
            assert_eq!(r[m],1);self.rows[m]=Some(r);true
        }else{false}
    }
    fn rank(&self)->usize{self.rows.iter().flatten().count()}
    fn contains(&self,r:Row)->bool{self.remainder(r)==[0;16]}
    fn same(&self,b:&Self)->bool{
        self.p==b.p && self.rank()==b.rank()
            && self.rows.iter().flatten().all(|&r|b.contains(r))
            && b.rows.iter().flatten().all(|&r|self.contains(r))
    }
    fn lift(&self)->Self{let mut s=self.clone();s.d+=1;s}
    fn pass(&mut self)->bool{
        let old=self.rows;let mut changed=false;
        for (m,g) in old.into_iter().enumerate(){
            if m.count_ones()<self.d{if let Some(g)=g{
                for v in VARS{changed|=self.insert(shift(&g,v));}
            }}
        }changed
    }
    fn close(&mut self,cap:usize)->Result<Vec<usize>,Vec<usize>>{
        let mut ranks=vec![self.rank()];
        for _ in 0..cap{
            if !self.pass(){return Ok(ranks)}
            ranks.push(self.rank());
        }Err(ranks) // even if last allowed pass reached full rank
    }
}
fn from_input(p:u32,d:u32,g:Row)->Space{
    let mut s=Space::new(p,d);s.insert(g);
    s.close(16).expect("toy fixed point");s
}
fn check(p:u32,gs:&[Row],expected_w:usize,expected_seed:usize,
         expected_ranks:&[usize],counts:seeds::Counts,unit:bool){
    let w=from_input(p,2,gs[0]);assert_eq!(w.rank(),expected_w);
    let leads:Vec<u32>=gs.iter().map(|g|lead(g).unwrap() as u32).collect();
    let mut cone=Space::new(p,2);
    for m in 0usize..16{
        if m.count_ones()>2{continue}
        if let Some(i)=leads.iter().position(|&l|(l as usize)&m==l as usize){
            cone.insert(shift(&gs[i],m^leads[i] as usize));
        }
    }assert!(w.same(&cone));
    let mut explicit=w.lift();
    for (m,g) in w.rows.iter().enumerate(){
        if m.count_ones()==2{if let Some(g)=g{
            for v in VARS{explicit.insert(shift(g,v));}
        }}
    }
    let mut implicit=w.lift();
    let c=seeds::schedule(2,2,&leads,||true,|i,h|{
        implicit.insert(shift(&gs[i],h as usize));true
    }).unwrap();assert_eq!(c,counts);
    assert_eq!(explicit.rank(),expected_seed);assert!(explicit.same(&implicit));
    assert!(!implicit.contains(mono(0)));
    let mut capped=implicit.clone();assert_eq!(capped.close(0),Err(vec![expected_seed]));
    assert_eq!(explicit.close(16).unwrap().as_slice(),expected_ranks);
    assert_eq!(implicit.close(16).unwrap().as_slice(),expected_ranks);
    let direct=from_input(p,3,gs[0]);
    assert!(direct.same(&implicit));assert!(direct.same(&explicit));
    assert_eq!(direct.contains(mono(0)),unit);
}
#[test]fn nonunit_exact_control(){
    for p in [65537,163841]{
        let mut g=mono(1);g[0]=p-1;let mut h=mono(2);h[0]=p-1;
        check(p,&[g,h],7,11,&[11],seeds::Counts{
            pivots:5,shifts:20,carry_zero:5,duplicates:4,emitted:11},false);
    }
}
#[test]fn late_unit_exact_control(){
    for p in [65537,163841]{
        check(p,&[mono(5)],1,5,&[5,10,14,15],seeds::Counts{
            pivots:1,shifts:4,carry_zero:0,duplicates:0,emitted:4},true);
    }
}
