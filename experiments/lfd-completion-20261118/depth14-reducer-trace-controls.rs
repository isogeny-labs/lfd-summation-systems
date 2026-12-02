//! LFD-DEPTH14-INPUT-CERTIFICATE: deterministic matched selector qualification.
//! UNCOMPILED and UNEXECUTED. Not a proof of membership or closedness.
//! Match the immutable first-divisor semantics of compact_conditions_independent.py
//! (04e2029744f904067f86e243efa5a3b77eb04764), not an arbitrary normal form.
//! Both arms share the same arithmetic here to isolate selector differences.
//! Independent arithmetic comparison with the existing checker is a later gate.
//! Frozen synthetic fixtures below: k=14, D=6, p=65537 and 163841; no RNG.
//! Run on authorized local host only, record rustc --version --verbose:
//! rustc --edition=2021 --test depth14-reducer-trace-controls.rs -o /tmp/depth14-trace
//! /tmp/depth14-trace --test-threads=1
#[path="depth14-first-divisor-index.rs"]
mod index;
use std::collections::BTreeMap;
type Row=BTreeMap<u32,u32>;
const K:u32=14;
const N:u32=28;
const D:u32=6;
const MASK:u32=(1<<K)-1;
fn lead(r:&Row)->Option<u32>{r.keys().copied().max_by_key(|x|(x.count_ones(),*x))}
fn valid(r:&Row,p:u32)->bool{r.iter().all(|(&m,&c)|m<(1<<N)&&m.count_ones()<=D&&c>0&&c<p)}
fn mul(a:u32,b:u32)->u32{(((a&MASK)+(b&MASK))&MASK)|((((a>>K)+(b>>K))&MASK)<<K)}
fn sub(r:&mut Row,m:u32,c:u32,p:u32){
    let v=(r.get(&m).copied().unwrap_or(0)+p-c)%p;
    if v==0{r.remove(&m);}else{r.insert(m,v);}
}
#[derive(Debug,PartialEq,Eq)]
enum Step{Reduce{mask:u32,id:usize,h:u32,c:u32},Keep{mask:u32,c:u32}}
#[derive(Debug,PartialEq,Eq)]
enum Stop{Done,Cap,Invalid}
#[derive(Debug,PartialEq,Eq)]
struct Outcome{stop:Stop,trace:Vec<Step>,pending:Row,remainder:Row}
fn run(g:&[Row],input:&Row,p:u32,cap:usize,indexed:bool)->Outcome{
    let mut o=Outcome{stop:Stop::Invalid,trace:vec![],pending:input.clone(),remainder:Row::new()};
    if ![65537,163841].contains(&p)||!valid(input,p){return o;}
    let mut leads=Vec::new();
    for r in g{
        if !valid(r,p){return o;}
        let Some(l)=lead(r)else{return o;};
        if r[&l]!=1{return o;}
        leads.push(l);
    }
    let idx=if indexed{
        match index::PivotIndex::build(N,D,&leads,||true){Ok(v)=>Some(v),Err(_)=>return o}
    }else{None};
    while let Some(m)=lead(&o.pending){
        if o.trace.len()==cap{o.stop=Stop::Cap;return o;}
        let c=o.pending[&m];
        let j=match &idx{Some(a)=>match a.first_divisor(m){Ok(v)=>v,Err(_)=>return o},
            None=>leads.iter().position(|&l|l&m==l)};
        if let Some(j)=j{
            let h=m^leads[j];
            if h.count_ones()+leads[j].count_ones()>D{return o;}
            let mut product=Row::new();
            for (&x,&v) in &g[j]{
                let y=mul(x,h);
                // Multiplication translates each chain exponent, hence is injective.
                if product.insert(y,v).is_some(){return o;}
            }
            if lead(&product)!=Some(m)||product.get(&m)!=Some(&1){return o;}
            for (&y,&v) in &product{sub(&mut o.pending,y,((c as u64*v as u64)%p as u64)as u32,p);}
            o.trace.push(Step::Reduce{mask:m,id:j,h,c});
        }else{
            o.pending.remove(&m);o.remainder.insert(m,c);
            o.trace.push(Step::Keep{mask:m,c});
        }
    }
    o.stop=Stop::Done;o
}
fn row(v:&[(u32,u32)])->Row{v.iter().copied().collect()}
fn matched(g:&[Row],input:&Row,p:u32,cap:usize)->Outcome{
    let a=run(g,input,p,cap,false);let b=run(g,input,p,cap,true);
    assert_eq!(a,b);a
}
#[test]
fn duplicate_and_first_divisor(){
    // g0=x0*x1+x1, g1=x0+1, g2=x0*x1+1.
    // For input x0*x1, first row leaves -x1; g1 cannot reduce it.
    for p in [65537,163841]{
        let g=[row(&[(3,1),(2,1)]),row(&[(1,1),(0,1)]),row(&[(3,1),(0,1)])];
        let o=matched(&g,&row(&[(3,1)]),p,8);
        assert_eq!(o.stop,Stop::Done);
        assert_eq!(o.trace,vec![Step::Reduce{mask:3,id:0,h:0,c:1},Step::Keep{mask:2,c:p-1}]);
        assert_eq!(o.remainder,row(&[(2,p-1)]));
        // Changing order is a different reduction contract even if final remainder matches.
        let g2=[g[1].clone(),g[0].clone(),g[2].clone()];
        let t=matched(&g2,&row(&[(3,1)]),p,8);
        assert_ne!(o.trace,t.trace);
    }
}
#[test]
fn carry_and_wrap(){
    for p in [65537,163841]{
        // (x1+x0)*x0 = x1*x0+x1.
        let o=matched(&[row(&[(2,1),(1,1)])],&row(&[(3,1)]),p,8);
        assert_eq!(o.stop,Stop::Done);assert_eq!(o.remainder,row(&[(1,1)]));
        // (y0+x13)*x13 = y0*x13+1, because x13^2=1.
        let hi=1<<13;let y=1<<14;
        let o=matched(&[row(&[(y,1),(hi,1)])],&row(&[(hi|y,1)]),p,8);
        assert_eq!(o.stop,Stop::Done);assert_eq!(o.remainder,row(&[(0,p-1)]));
    }
}
#[test]
fn exact_cap_and_zero(){
    for p in [65537,163841]{
        let g=[row(&[(3,1),(2,1)])];let input=row(&[(3,1)]);
        let a=matched(&g,&input,p,0);assert_eq!(a.stop,Stop::Cap);assert_eq!(a.pending,input);
        let a=matched(&g,&input,p,1);assert_eq!(a.stop,Stop::Cap);assert_eq!(a.pending,row(&[(2,p-1)]));
        let a=matched(&g,&input,p,2);assert_eq!(a.stop,Stop::Done);
        let a=matched(&g,&g[0],p,1);assert_eq!(a.stop,Stop::Done);assert!(a.remainder.is_empty());
        let a=matched(&g,&Row::new(),p,0);assert_eq!(a.stop,Stop::Done);
    }
}
#[test]
fn refuses_bad_rows(){
    for p in [65537,163841]{
        for g in [Row::new(),row(&[(1,2)]),row(&[(1<<28,1)]),row(&[(127,1)]),row(&[(1,p)])]{
            let a=matched(&[g],&row(&[(1,1)]),p,8);assert_eq!(a.stop,Stop::Invalid);
        }
    }
}
