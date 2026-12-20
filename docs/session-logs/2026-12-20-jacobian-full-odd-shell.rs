// Conditional (3,7) full-odd-moment shell overlay; no RNG or target geometry.
// Frozen shell radius (square cost) 128; 100000 distinct state ceiling per arm.
// If censored, keep the previous proven T rather than treating partial coverage as complete.
mod packed_source {
    include!("2026-12-20-jacobian-newton-energy-coverage.rs");
    pub fn evaluate(e:u64,cap4:u64)->bool {
        let mut lower=Nat::one(); lower.mul(ELL); lower.times_pow(131,7);
        packed(65,393,917*e,cap4.min(917*e),&lower).0
    }
}
use std::collections::{BTreeSet,VecDeque};
const P:i64=131;
const RADIUS:i64=128;
const LIMIT:usize=100_000;
fn sq(v:&[i64])->i64 {v.iter().map(|r|r*r).sum()}
fn offsets(v:&[i64])->i64 {v.iter().map(|r|(4*r-P).pow(2)).sum()}
fn moment(v:&[i64],k:u32)->i64 {
    v.iter().map(|r|r.pow(k).rem_euclid(P)).sum::<i64>().rem_euclid(P)
}
fn legal(v:&[i64])->bool {
    v.iter().all(|&r|(1..=65).contains(&r)) && v.windows(2).all(|w|w[0]<w[1])
}
fn base(e:usize)->Vec<i64> {
    let e=e as i64;
    let s=262-e*(e+1)/2;
    let q=s.div_euclid(e); let rem=s.rem_euclid(e);
    (1..=e).map(|i|i+q+if i>e-rem {1}else{0}).collect()
}
fn children(v:&[i64])->Vec<Vec<i64>> {
    let mut out=Vec::new();
    for i in 0..v.len(){for j in i+1..v.len(){
        let mut w=v.to_vec(); w[i]-=1; w[j]+=1;
        if legal(&w){out.push(w);}
    }}
    out
}
#[derive(Debug)]
struct Shell { count:usize, cubic:usize, full:usize, min3:Option<i64>, min5:Option<i64>, censored:bool }
fn shell(e:usize,radius:i64,limit:usize)->Shell {
    assert!(limit>=1 && radius>=0 && radius%2==0);
    let v=base(e); assert!(legal(&v)); assert_eq!(v.iter().sum::<i64>(),262);
    let s0=sq(&v);
    let mut seen=BTreeSet::new();seen.insert(v.clone());
    let mut todo=VecDeque::new();todo.push_back(v);
    let mut out=Shell{count:0,cubic:0,full:0,min3:None,min5:None,censored:false};
    while let Some(v)=todo.pop_front(){
        let cost=sq(&v)-s0;assert!(cost>=0 && cost<=radius && cost%2==0);
        assert_eq!(moment(&v,1),0);out.count+=1;
        if moment(&v,3)==0 {
            out.cubic+=1;out.min3=Some(out.min3.map_or(cost,|x|x.min(cost)));
            if moment(&v,5)==0 {
                out.full+=1;out.min5=Some(out.min5.map_or(cost,|x|x.min(cost)));
            }
        }
        for w in children(&v){
            let next=sq(&w)-s0;assert!(next>=cost+4);
            if next<=radius && !seen.contains(&w){
                if seen.len()==limit{out.censored=true;return out;}
                seen.insert(w.clone());todo.push_back(w);
            }
        }
    }
    assert_eq!(out.count,seen.len());out
}
// Loss in units of 1/(12*p^2), using global quadratic and local 7/6 bound.
// Noncentral and negative-sine cases separately covered by T<=p^2.
fn cap(e:u64,t:i64,local:bool)->u64 {
    assert!(t>=0 && t<=P*P);
    let den=12*(P*P) as u128;
    let t=t as u128;
    let mut loss=12*t;
    if local {loss=loss.max((14*t).min(den/4));}
    let n=e as u128*den-loss;
    ((28*n*n+den*den-1)/(den*den)) as u64
}
#[test]
fn odd_shell_controls(){
    assert_eq!(base(7),vec![34,35,36,37,39,40,41]);
    assert_eq!(base(9),vec![25,26,27,28,29,30,31,32,34]);
    assert_eq!(offsets(&base(7)),3119);assert_eq!(offsets(&base(9)),3009);
    assert_eq!(moment(&base(7),3),81);assert_eq!(moment(&base(9),3),17);
    assert!(!legal(&[1,1]));assert!(!legal(&[1,130]));
    let a=shell(7,8,LIMIT);assert_eq!(a.count,3);assert_eq!(a.cubic,0);assert!(!a.censored);
    let b=shell(9,20,LIMIT);assert_eq!(b.count,3);assert_eq!(b.cubic,0);assert!(!b.censored);
    assert!(shell(7,128,1).censored);
    assert_eq!(cap(7,3279,false),1299);assert_eq!(cap(9,3361,false),2171);
    assert!(cap(7,3279,true)<=1288);assert!(cap(9,3361,true)<=2155);
    // (157/50)^2/8 - (22/7)^4/1536 > 7/6, exact cross multiplication.
    assert!((24649i64*6-7*20000)*2401*1536>234256i64*6*20000);
}
#[test]
fn odd_shell_trace(){
    for (e,old_t,old_cap) in [(7usize,3279,1307u64),(9,3361,2185)] {
        let s=shell(e,RADIUS,LIMIT);
        let t=if s.censored {old_t} else {
            (offsets(&base(e))+16*s.min5.unwrap_or(RADIUS+2)).max(old_t).min(P*P)
        };
        let c=cap(e as u64,t,true);
        let prior_cut=packed_source::evaluate(e as u64,old_cap);
        let cut=packed_source::evaluate(e as u64,c);
        assert!(!prior_cut); assert!(c<=old_cap);
        println!("odd-shell e={e} radius={RADIUS} states={} cubic={} full={} min3={:?} min5={:?} censored={} T={t} cap4={c} previous_cut={prior_cut} strict_cut={cut}",s.count,s.cubic,s.full,s.min3,s.min5,s.censored);
    }
}
