// Direct-integer VIPR root provenance preflight, NOT a proof checker.
// A caller must independently authenticate the exact root bytes and verify
// the SAME certificate bytes using the pinned VIPR checker. No solver dispatch.
use std::collections::{HashSet,BTreeMap};
use std::io::{self,Read};
use std::fs::File;
const CAP:usize=32*1024*1024;
const N:usize=149;
const M:usize=59941;
const HEADER:&str="jacobian-relaxed-root/v1 3 17 149 59941 59811 790 free-integer bc7853732ed34ebf7d3b8d271622bbb249799492 0a747e96888806b81562fbba94c8f6538e7f8750 8cc993ce2c351463618fc3d8b29c4f59a0851bdd f0bef32a46e15cc0e5e4561f3eea90a15798c9eb13ddc7aec7bf0843348f888c";
type R<T>=Result<T,&'static str>;
#[derive(Clone,Debug,Hash,PartialEq,Eq)]
struct Row {rhs:String, terms:Vec<(usize,String)>}
fn nat(s:&str)->R<usize>{
    if s.is_empty()||!s.bytes().all(|b|b.is_ascii_digit())||(s.len()>1&&s.starts_with('0')){return Err("index syntax")}
    s.parse().map_err(|_|"index overflow")
}
fn integer(s:&str)->R<String>{
    let a=s.strip_prefix('-').unwrap_or(s);
    if a.is_empty()||a.len()>272||!a.bytes().all(|b|b.is_ascii_digit())||(a.len()>1&&a.starts_with('0'))||s=="-0"{return Err("integer syntax or limit")}
    Ok(s.to_owned())
}
fn neg(s:&str)->String{if s=="0"{"0".into()}else if let Some(a)=s.strip_prefix('-'){a.into()}else{format!("-{}",s)}}
impl Row {
    fn reversed(&self)->Self{Self{rhs:neg(&self.rhs),terms:self.terms.iter().map(|(j,a)|(*j,neg(a))).collect()}}
}
struct Tokens<'a>(std::str::SplitAsciiWhitespace<'a>);
impl<'a> Tokens<'a>{
    fn new(s:&'a str)->Self{Self(s.split_ascii_whitespace())}
    fn take(&mut self)->R<&'a str>{self.0.next().ok_or("truncated input")}
    fn expect(&mut self,s:&str)->R<()>{if self.take()?!=s{Err("unexpected token")}else{Ok(())}}
    fn nat(&mut self)->R<usize>{nat(self.take()?)}
    fn int(&mut self)->R<String>{integer(self.take()?)}
}
fn ascii(s:&str)->R<()>{if s.len()>CAP||!s.bytes().all(|b|b.is_ascii_graphic()||matches!(b,b' '|b'\t'|b'\n'|b'\r')){Err("byte cap or character")}else{Ok(())}}
fn terms(t:&mut Tokens<'_>, map:&[usize], count:usize)->R<Vec<(usize,String)>>{
    if count>map.len(){return Err("too many terms")}
    let mut v=BTreeMap::new();
    for _ in 0..count {
        let j=*map.get(t.nat()?).ok_or("variable index")?;
        let a=t.int()?;
        if a=="0"||v.insert(j,a).is_some(){return Err("zero or duplicate term")}
    }
    Ok(v.into_iter().collect())
}
fn source(s:&str)->R<HashSet<Row>>{
    ascii(s)?;
    let mut lines=s.lines();
    if lines.next()!=Some(HEADER){return Err("root header")}
    let ids:Vec<_>=(0..N).collect();
    let mut rows=HashSet::new();
    for i in 0..M{
        let line=lines.next().ok_or("root truncated")?;
        if line.len()>41000{return Err("root line cap")}
        let mut t=Tokens::new(line);
        t.expect(if i<59811{"r"}else{"s"})?;
        if t.nat()?!=i{return Err("root row index")}
        let rhs=t.int()?;let k=t.nat()?;
        if k==0{return Err("empty root row")}
        let row=Row{rhs,terms:terms(&mut t,&ids,k)?};
        if t.0.next().is_some(){return Err("extra root token")}
        rows.insert(row);
    }
    if lines.next().is_some(){return Err("extra root line")}
    Ok(rows)
}
// Strict subset: zero objective, all source integer variables, uniform
// xN or t_xN names, exact integer rows (no scaling or implied-row search).
// Every CON row, including the first b bound rows, is authenticated.
// DER contents deliberately left to a separate checker; output is NOT a verdict.
fn authenticate(s:&str,n:usize,max_rows:usize,rows:&HashSet<Row>)->R<(usize,usize)>{
    ascii(s)?;
    let mut s=s;
    while s.starts_with('%'){s=s.split_once('\n').ok_or("unterminated comment")?.1;}
    let mut t=Tokens::new(s);
    t.expect("VER")?;t.expect("1.0")?;t.expect("VAR")?;
    if t.nat()?!=n{return Err("dimension")}
    let mut map=Vec::with_capacity(n);
    let mut seen=HashSet::new();
    let mut transformed=None;
    for _ in 0..n{
        let name=t.take()?;
        let tr=name.starts_with("t_");
        if transformed.is_some_and(|v|v!=tr){return Err("mixed name namespace")}
        transformed=Some(tr);
        let j=nat(name.strip_prefix(if tr{"t_x"}else{"x"}).ok_or("variable name")?)?;
        if j>=n||!seen.insert(j){return Err("nonbijective variable map")}
        map.push(j);
    }
    t.expect("INT")?;
    if t.nat()?!=n{return Err("not all integer")}
    seen.clear();
    for _ in 0..n{let j=t.nat()?;if j>=n||!seen.insert(j){return Err("integer indices")}}
    t.expect("OBJ")?;t.expect("min")?;
    if t.nat()?!=0{return Err("nonzero objective or noncanonical zero")}
    t.expect("CON")?;
    let m=t.nat()?;let b=t.nat()?;
    if m==0||m>max_rows||b>m{return Err("constraint count")}
    let mut names=HashSet::new();
    for i in 0..m{
        let name=t.take()?;
        if name.len()>256||!name.bytes().all(|a|a.is_ascii_alphanumeric()||matches!(a,b'_'|b'-'|b'.'))||!names.insert(name){return Err("constraint name")}
        let sense=t.take()?;
        let rhs=t.int()?;let k=t.nat()?;
        if k==0||(i<b&&k!=1){return Err("unsupported zero or bound row")}
        let row=Row{rhs,terms:terms(&mut t,&map,k)?};
        let matched=match sense{
            "G"=>rows.contains(&row),
            "L"=>rows.contains(&row.reversed()),
            "E"=>rows.contains(&row)&&rows.contains(&row.reversed()),
            _=>return Err("constraint sense")
        };
        if !matched{return Err("unmatched certificate root")}
    }
    t.expect("RTP")?;t.expect("infeas")?;
    t.expect("SOL")?;if t.nat()?!=0{return Err("solutions in infeasibility claim")}
    t.expect("DER")?;if t.nat()?==0||t.0.next().is_none(){return Err("missing derivation body")}
    Ok((m,b))
}
fn read_bounded(path:&str)->io::Result<String>{
    let mut s=String::new();File::open(path)?.take((CAP+1) as u64).read_to_string(&mut s)?;
    if s.len()>CAP{return Err(io::Error::new(io::ErrorKind::InvalidData,"byte cap"))}
    Ok(s)
}
fn run()->Result<(),Box<dyn std::error::Error>>{
    let args:Vec<_>=std::env::args().collect();
    if args.len()!=3{return Err("usage: vipr-direct-root AUTHENTICATED_RELAXED_ROOT CERTIFICATE".into())}
    let root=read_bounded(&args[1])?;
    let cert=read_bounded(&args[2])?;
    let rows=source(&root)?;
    let (m,b)=authenticate(&cert,N,M,&rows)?;
    println!("DIRECT_ROOT_MATCH_ONLY vars={} rows={} bounds={} source_unique={} NO_PROOF_VERDICT",N,m,b,rows.len());
    Ok(())
}
fn main(){if let Err(e)=run(){eprintln!("UNRESOLVED {}",e);std::process::exit(2)}}
#[cfg(test)]
mod tests{
    use super::*;
    fn row(j:usize,a:&str,b:&str)->Row{Row{rhs:b.into(),terms:vec![(j,a.into())]}}
    fn prefix()->String{"VER 1.0\nVAR 2\nt_x1 t_x0\nINT 2\n1 0\nOBJ min\n0\n".into()}
    fn cert(body:&str)->String{format!("{}{}\nRTP infeas\nSOL 0\nDER 1\nunverified body\n",prefix(),body)}
    #[test]fn permutation_dropping_and_signed_bounds(){
        let rows=HashSet::from([row(0,"1","1"),row(0,"-1","0"),row(1,"1","-4")]);
        assert_eq!(authenticate(&cert("CON 2 1\nub L 0 1 1 1\nc G 1 1 1 1"),2,3,&rows),Ok((2,1)));
        for bad in ["CON 2 1\nub L 0 1 0 1\nc G 1 1 1 1","CON 2 1\nub L -1 1 1 1\nc G 1 1 1 1","CON 1 0\nc G 2 1 1 2","CON 1 0\nc G 1 2 1 1 1 1","CON 1 0\nc G 1 1 1 1/1"]{
            assert!(authenticate(&cert(bad),2,3,&rows).is_err(),"{bad}");
        }
    }
    #[test]fn extra_bound_false_infeasibility(){
        let rows=HashSet::from([row(0,"1","-1"),row(0,"-1","1")]); // x=-1 is feasible.
        assert_eq!(authenticate(&cert("CON 1 0\nc E -1 1 1 1"),2,3,&rows),Ok((1,0)));
        assert!(authenticate(&cert("CON 2 1\nlb G 0 1 1 1\nc E -1 1 1 1"),2,3,&rows).is_err());
        let one=HashSet::from([row(0,"1","-1")]);
        assert!(authenticate(&cert("CON 1 0\nc E -1 1 1 1"),2,3,&one).is_err());
    }
    #[test]fn domain_and_verdict_mutations(){
        let rows=HashSet::from([row(0,"1","1")]);
        let c=cert("CON 1 0\nc G 1 1 1 1");
        assert!(authenticate(&c,2,3,&rows).is_ok());
        for (a,b) in [("t_x1 t_x0","t_x0 t_x0"),("t_x1 t_x0","x1 t_x0"),("INT 2\n1 0","INT 2\n0 0"),("INT 2\n1 0","INT 1\n0"),("RTP infeas","RTP range -inf inf"),("SOL 0","SOL 1"),("DER 1","DER 0"),("VER 1.0","VER 1.1"),("OBJ min\n0","OBJ min\n1 0 1"),("CON 1 0","CON 1 2"),("unverified body","")]{
            assert!(authenticate(&c.replace(a,b),2,3,&rows).is_err(),"{a}");
        }
    }
    #[test]fn large_exact_decimal_and_caps(){
        let a="9".repeat(250);
        let rows=HashSet::from([row(0,&a,"-1")]);
        assert!(authenticate(&cert(&format!("CON 1 0\nc G -1 1 1 {a}")),2,3,&rows).is_ok());
        assert!(authenticate(&cert(&format!("CON 1 0\nc G -1 1 1 {}8",&a[..249])),2,3,&rows).is_err());
        assert!(integer(&"9".repeat(273)).is_err());
        assert!(ascii(&"x".repeat(CAP+1)).is_err());
        assert!(ascii("a\0b").is_err());
    }
}
