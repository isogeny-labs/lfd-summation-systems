// Canonical relaxed-root LP transport, not a SCIP readback or infeasibility proof.
// The relaxed root must be regenerated and hash-authenticated separately.
// First authenticate root bytes and replay against the frozen Rust generator.
use std::io::{self,BufRead,Write,BufReader,BufWriter};
use std::fs::File;
const HEADER:&str="jacobian-relaxed-root/v1 3 17 149 59941 59811 790 free-integer bc7853732ed34ebf7d3b8d271622bbb249799492 0a747e96888806b81562fbba94c8f6538e7f8750 8cc993ce2c351463618fc3d8b29c4f59a0851bdd f0bef32a46e15cc0e5e4561f3eea90a15798c9eb13ddc7aec7bf0843348f888c";
const SPECTRA:usize=59811;
const CAP:usize=32*1024*1024;
const LINE:usize=41_000;
fn bad()->io::Error{io::Error::new(io::ErrorKind::InvalidData,"LP transport mismatch or limit")}
fn read<R:BufRead>(r:&mut R,total:&mut usize)->io::Result<String>{
    let mut b=Vec::new();
    loop{
        let a=r.fill_buf()?;if a.is_empty(){return Err(bad())}
        let e=a.iter().position(|&c|c==b'\n');let n=e.map_or(a.len(),|i|i+1);
        if b.len()+n>LINE||*total+n>CAP{return Err(bad())}
        b.extend_from_slice(&a[..n]);r.consume(n);*total+=n;
        if e.is_some(){break}
    }
    b.pop();let s=String::from_utf8(b).map_err(|_|bad())?;
    if !s.bytes().all(|c|c==b' '||c.is_ascii_graphic()){return Err(bad())}
    Ok(s)
}
fn write<W:Write>(w:&mut W,s:&str,n:&mut usize)->io::Result<()>{
    *n=n.checked_add(s.len()+1).ok_or_else(bad)?;
    if *n>CAP||s.len()+1>LINE{return Err(bad())}
    w.write_all(s.as_bytes())?;w.write_all(b"\n")
}
fn nat(s:Option<&str>)->io::Result<usize>{
    let s=s.ok_or_else(bad)?;
    if s.is_empty()||!s.bytes().all(|c|c.is_ascii_digit())||(s.len()>1&&s.starts_with('0')){return Err(bad())}
    s.parse().map_err(|_|bad())
}
fn dec(s:&str)->io::Result<&str>{
    let t=s.strip_prefix('-').unwrap_or(s);
    if t.is_empty()||t.len()>272||!t.bytes().all(|c|c.is_ascii_digit())||
        (t.len()>1&&t.starts_with('0'))||s=="-0"{return Err(bad())}
    Ok(s)
}
struct Row<'a>{rhs:&'a str, terms:Vec<(usize,&'a str)>}
fn parse(s:&str,i:usize,n:usize)->io::Result<Row<'_>>{
    let mut t=s.split(' ');
    if t.next()!=Some(if i<SPECTRA{"r"}else{"s"})||nat(t.next())?!=i{return Err(bad())}
    let rhs=dec(t.next().ok_or_else(bad)?)?;
    let count=nat(t.next())?;if count==0||count>n{return Err(bad())}
    let mut terms=Vec::new();
    for _ in 0..count {
        let j=nat(t.next())?;let a=dec(t.next().ok_or_else(bad)?)?;
        if j>=n||a=="0"||terms.last().is_some_and(|(k,_)|*k>=j){return Err(bad())}
        terms.push((j,a));
    }
    if t.next().is_some(){return Err(bad())}
    Ok(Row{rhs,terms})
}
fn encode(i:usize,row:&Row<'_>)->String{
    use std::fmt::Write as _;
    let mut s=format!(" r{}:",i);
    for &(j,a) in &row.terms {
        let (sign,abs)=a.strip_prefix('-').map_or(("+",a),|v|("-",v));
        write!(&mut s," {} {} x{}",sign,abs,j).unwrap();
    }
    write!(&mut s," >= {}",row.rhs).unwrap();s
}
// Strict parser for this subset of the CPLEX LP grammar. Compare each signed
// magnitude, variable name, inequality direction and RHS to the authenticated
// source row. No float parser, no algebraic normalization, no implicit bounds.
fn check_lp(s:&str,i:usize,row:&Row<'_>)->io::Result<()>{
    let mut t=s.split(' ');
    if t.next()!=Some("")||t.next()!=Some(format!("r{}:",i).as_str()){return Err(bad())}
    for &(j,a) in &row.terms{
        let sign=t.next().ok_or_else(bad)?;let abs=t.next().ok_or_else(bad)?;
        if dec(abs)?!=abs||abs.starts_with('-')||abs=="0"{return Err(bad())}
        let value=match sign{"+"=>abs.to_owned(),"-"=>format!("-{}",abs),_=>return Err(bad())};
        if value!=a||t.next()!=Some(format!("x{}",j).as_str()){return Err(bad())}
    }
    if t.next()!=Some(">=")||t.next()!=Some(row.rhs)||t.next().is_some(){return Err(bad())}
    Ok(())
}
fn pre()->[&'static str;3]{["Minimize"," obj: 0 x0","Subject To"]}
fn tail(n:usize)->Vec<String>{
    let mut t=vec!["Bounds".into()];
    for j in 0..n{t.push(format!(" x{} free",j));}
    t.push("Generals".into());
    for j in 0..n{t.push(format!(" x{}",j));}
    t.push("End".into());t
}
fn export<R:BufRead,W:Write>(mut root:R,mut out:W,header:&str,n:usize,m:usize)->io::Result<(usize,usize)>{
    let(mut a,mut b)=(0,0);
    if read(&mut root,&mut a)?!=header{return Err(bad())}
    for s in pre(){write(&mut out,s,&mut b)?}
    for i in 0..m{let s=read(&mut root,&mut a)?;write(&mut out,&encode(i,&parse(&s,i,n)?),&mut b)?;}
    if !root.fill_buf()?.is_empty(){return Err(bad())}
    for s in tail(n){write(&mut out,&s,&mut b)?}
    out.flush()?;Ok((a,b))
}
fn verify<R:BufRead,L:BufRead>(mut root:R,mut lp:L,header:&str,n:usize,m:usize)->io::Result<(usize,usize)>{
    let(mut a,mut b)=(0,0);
    if read(&mut root,&mut a)?!=header{return Err(bad())}
    for s in pre(){if read(&mut lp,&mut b)?!=s{return Err(bad())}}
    for i in 0..m{let s=read(&mut root,&mut a)?;check_lp(&read(&mut lp,&mut b)?,i,&parse(&s,i,n)?)?;}
    for s in tail(n){if read(&mut lp,&mut b)?!=s{return Err(bad())}}
    if !root.fill_buf()?.is_empty()||!lp.fill_buf()?.is_empty(){return Err(bad())}
    Ok((a,b))
}
fn run()->io::Result<()>{
    let args:Vec<_>=std::env::args().collect();
    if args.len()<3{return Err(bad())}
    let root=BufReader::new(File::open(&args[2])?);
    let (a,b)=match args[1].as_str(){
        "export" if args.len()==3=>export(root,BufWriter::new(io::stdout().lock()),HEADER,149,59941)?,
        "verify" if args.len()==4=>verify(root,BufReader::new(File::open(&args[3])?),HEADER,149,59941)?,
        _=>return Err(bad())
    };
    eprintln!("RELAXED_LP_TRANSPORT_OK rows=59941 variables=149 root_bytes={} lp_bytes={}",a,b);Ok(())
}
fn main(){if let Err(e)=run(){eprintln!("UNRESOLVED {}",e);std::process::exit(2);}}
#[test]fn relaxed_lp_controls(){
    let large="9".repeat(244);
    let root=format!("toy\nr 0 -1 2 0 -2 1 {}\nr 1 1 1 1 -1\n",large);
    let mut lp=Vec::new();export(root.as_bytes(),&mut lp,"toy",2,2).unwrap();
    verify(root.as_bytes(),lp.as_slice(),"toy",2,2).unwrap();
    let s=String::from_utf8(lp).unwrap();
    for changed in [s.replace("x0 free","x0 >= 0"),s.replace("Generals","Bounds"),
        s.replace("- 2 x0","+ 2 x0"),s.replace(">= -1","<= -1"),
        s.replace(&large,&("8".to_owned()+&large[1..])),s.replace("x1 free","x0 free"),
        s.replace(" obj: 0 x0"," obj: 1 x0"),s.replace(" r1:"," r0:"),
        s.replace("End\n","End\n\n")]{
        assert!(verify(root.as_bytes(),changed.as_bytes(),"toy",2,2).is_err());
    }
    assert!(parse("r 0 0 2 0 1 0 2",0,2).is_err());
    assert!(parse("r 0 0 1 1 0",0,2).is_err());
}

#[test]fn relaxed_lp_boundary_controls(){
    let a=parse("r 59810 -1 1 0 -2",59810,149).unwrap();
    let b=parse("s 59811 -1 1 0 -2",59811,149).unwrap();
    assert!(check_lp(&encode(59810,&a),59810,&a).is_ok());
    assert!(check_lp(&encode(59811,&b),59811,&b).is_ok());
    assert!(parse("s 59810 -1 1 0 -2",59810,149).is_err());
    assert!(parse("r 59811 -1 1 0 -2",59811,149).is_err());
    assert!(parse("s 59811 -1 1 149 -2",59811,149).is_err());
    assert!(parse("s 59811 -1 1 0 -0",59811,149).is_err());
    assert!(check_lp(" r59811: + 2 x0 >= -1",59811,&b).is_err());
    assert!(check_lp(" r59811: - 2 x0 >= -2",59811,&b).is_err());
    assert!(check_lp(" r59811: - 2 x1 >= -1",59811,&b).is_err());
}
