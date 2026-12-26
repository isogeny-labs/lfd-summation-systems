//! Independent readback of frozen e=7 test output. Rust 1.85.1.
use std::collections::{BTreeMap,BTreeSet};
type Row=([i32;3],Vec<i32>);
const P:i32=131;
fn m(x:i32)->i32{x.rem_euclid(P)}
fn pow(mut x:i32,mut n:u32)->i32{let mut y=1;while n>0{if n&1==1{y=m(y*x);}x=m(x*x);n>>=1;}y}
fn inv(x:i32)->i32{assert_ne!(m(x),0);pow(m(x),129)}
fn roots(c:[i32;3])->Vec<i32>{
    (1..P).filter(|&r|{let y=m(r*r);m(r*m(m(m(y+c[2])*y+c[1])*y+c[0])+1)==0}).collect()
}
fn parse(s:&str)->(Vec<Row>,usize){
    let mut rows=Vec::new();let mut terminal=None;
    for raw in s.lines(){
        let line=raw.strip_prefix("test exact_normalized_e7 ... ").unwrap_or(raw);
        if let Some(rest)=line.strip_prefix("support,"){
            assert!(terminal.is_none(),"support after terminal");
            let v:Vec<_>=rest.split(',').collect();assert_eq!(v.len(),4);
            let c=[v[0].parse().unwrap(),v[1].parse().unwrap(),v[2].parse().unwrap()];
            let rs=v[3].split(':').map(|x|x.parse().unwrap()).collect();
            rows.push((c,rs));
        }else if let Some(rest)=line.strip_prefix("complete,triples=349440,cubics=2248091,normalized="){
            assert!(terminal.is_none(),"duplicate terminal");
            terminal=Some(rest.strip_suffix(",censors=0").unwrap().parse::<usize>().unwrap());
        }else if line.contains("support,")||line.contains("complete,"){panic!("malformed receipt row")}
    }
    let n=terminal.expect("missing terminal");assert_eq!(rows.len(),n);
    (rows,n)
}
fn product_at(rs:&[i32],x:i32)->i32{rs.iter().fold(1,|a,&r|m(a*(x-r)))}
fn moment(rs:&[i32],k:u32)->i32{m(rs.iter().map(|&r|pow(r,k)).sum())}
fn verify(rows:Vec<Row>,n:usize){
    assert!(n<=9130);
    let mut seen=BTreeSet::new();
    let mut pairs:BTreeMap<(i32,i32),(usize,BTreeSet<i32>)>=BTreeMap::new();
    for (c,rs) in rows{
        assert!(c.iter().all(|&x|(0..P).contains(&x)));
        assert!(seen.insert(c));
        assert_eq!(rs.len(),7);assert_eq!(rs,roots(c));
        assert_eq!(rs.iter().map(|&r|m(r*r)).collect::<BTreeSet<_>>().len(),7);
        for k in [1,3,5]{assert_eq!(moment(&rs,k),0);}
        assert_eq!(moment(&rs,7),P-7);
        for i in 0..7{for j in i+1..7{
            let (r,s)=(rs[i],rs[j]);let entry=pairs.entry((r,s)).or_default();
            entry.0+=1;assert!(entry.0<=24);
            for (k,&x) in rs.iter().enumerate(){if k!=i&&k!=j{assert!(entry.1.insert(x),"pair remainders overlap");}}
        }}
    }
    assert_eq!(seen.len(),n);
    assert_eq!(pairs.values().map(|x|x.0).sum::<usize>(),21*n);
    let mut maximal=0;
    let mut distribution=[0usize;25];
    for ((r,s),(degree,used)) in pairs{
        distribution[degree]+=1;
        if degree!=24{continue;}maximal+=1;assert_eq!(used.len(),120);
        let l:Vec<_>=(1..P).filter(|x|*x!=r&&*x!=s&&*x!=P-r&&*x!=P-s&&!used.contains(x)).collect();
        assert_eq!(l.len(),6);
        for k in [1,3,5,7]{assert_eq!(moment(&l,k),m(24*(pow(r,k)+pow(s,k)+if k==7{7}else{0})));}
        let a=m(r+s);let b=m(r*s);
        assert_eq!(product_at(&l,0),m(-pow(b,22)));
        assert_eq!(product_at(&l,P-r),m(-pow(m(r*a),24)*inv(m(2*m(r*r)*m(r*r-s*s)))));
        assert_eq!(product_at(&l,P-s),m(-pow(m(s*a),24)*inv(m(2*m(s*s)*m(s*s-r*r)))));
    }
    assert!(maximal<=384);
    distribution[0]=8320-distribution[1..].iter().sum::<usize>();
    println!("pair_degrees,{distribution:?}");
    println!("readback,normalized={n},maximal_pairs={maximal},complete");
}
#[test]fn matched_controls(){
    assert_eq!(m(2*inv(2)),1);
    assert_eq!(product_at(&[1,2],0),2);assert_eq!(product_at(&[1,2],3),2);
    assert_eq!(moment(&[1,2],3),9);
    let rs=roots([37,82,10]);assert!(rs.contains(&1)&&rs.contains(&2)&&rs.contains(&3));
    let (rows,n)=parse("test exact_normalized_e7 ... support,37,82,10,1:2:3\ncomplete,triples=349440,cubics=2248091,normalized=1,censors=0\n");
    assert_eq!(rows,vec![([37,82,10],vec![1,2,3])]);assert_eq!(n,1);
    for bad in ["","complete,triples=349440,cubics=2248091,normalized=1,censors=0","complete,triples=349440,cubics=2248091,normalized=0,censors=1","support,1,2,3\n"]{
        assert!(std::panic::catch_unwind(||parse(bad)).is_err());
    }
}
#[test]fn readback_frozen_output(){
    let s=std::fs::read_to_string(std::env::var("JACOBIAN_E7_LOG").expect("receipt path")).unwrap();
    let (rows,n)=parse(&s);verify(rows,n);
}
