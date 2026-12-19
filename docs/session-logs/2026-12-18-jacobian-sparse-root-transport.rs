// Deterministic sparse transport for the frozen d=3,k=17 root.
// No solver invocation; no certificate or geometric verdict.
mod frozen {
    include!("2026-12-18-jacobian-certificate-intake.rs");
    use std::io::{self, BufRead, Write};
    const HEADER: &str = "jacobian-root/v1 3 17 149 59941 0a747e96888806b81562fbba94c8f6538e7f8750 8cc993ce2c351463618fc3d8b29c4f59a0851bdd f0bef32a46e15cc0e5e4561f3eea90a15798c9eb13ddc7aec7bf0843348f888c";
    const BYTE_CAP: usize = 32 * 1024 * 1024;
    const LINE_CAP: usize = 41_000;
    fn target() -> Root {
        assert_eq!(COVERAGE.lines().filter(|l| *l=="3 17 1 1 1").count(),1);
        let root=roots(3,17,&archived_table());
        assert_eq!((root.n,root.rows.len()),(149,59941));
        root
    }
    fn decimal(z:&Z)->String {
        // The inherited Z::dec has a fixed 1024-byte buffer; enforce
        // a much smaller bound before invoking it on root coefficients.
        assert!(bits(z)<=900);
        z.dec()
    }
    fn row_text(i:usize,r:&Row)->String {
        use std::fmt::Write as _;
        let mut s=format!("r {} {} {}",i,decimal(&r.rhs),r.terms.len());
        for (&j,a) in &r.terms {write!(&mut s," {} {}",j,decimal(a)).unwrap();}
        s.push('\n');s
    }
    fn emit_line<W:Write>(w:&mut W,s:&str,total:&mut usize)->io::Result<()> {
        *total=total.checked_add(s.len()).ok_or_else(bad)?;
        if *total>BYTE_CAP||s.len()>LINE_CAP{return Err(bad())}
        w.write_all(s.as_bytes())
    }
    fn bad()->io::Error {io::Error::new(io::ErrorKind::InvalidData,"root transport mismatch or limit")}
    fn export<W:Write>(root:&Root,mut w:W)->io::Result<usize>{
        let mut total=0;
        emit_line(&mut w,&format!("{}\n",HEADER),&mut total)?;
        for (i,r) in root.rows.iter().enumerate(){emit_line(&mut w,&row_text(i,r),&mut total)?;}
        w.flush()?;Ok(total)
    }
    // Read at most one bounded line; never allocate an unbounded line
    // from the solver-facing stream.
    fn line<R:BufRead>(r:&mut R,total:&mut usize)->io::Result<String>{
        let mut bytes=Vec::new();
        loop {
            let b=r.fill_buf()?;
            if b.is_empty(){return Err(bad())}
            let end=b.iter().position(|&x|x==b'\n');
            let n=end.map_or(b.len(),|i|i+1);
            if bytes.len()+n>LINE_CAP||*total+n>BYTE_CAP{return Err(bad())}
            bytes.extend_from_slice(&b[..n]);r.consume(n);*total+=n;
            if end.is_some(){break}
        }
        bytes.pop();
        let s=String::from_utf8(bytes).map_err(|_|bad())?;
        if s.is_empty()||s.starts_with(' ')||s.ends_with(' ')||s.contains("  ")
            ||!s.bytes().all(|b|b==b' '||b.is_ascii_graphic()){return Err(bad())}
        Ok(s)
    }
    fn nat(s:Option<&str>)->io::Result<usize>{
        intake_nat(s.ok_or_else(bad)?).map_err(|_|bad())
    }
    fn integer(s:Option<&str>)->io::Result<Z>{parse_z(s.ok_or_else(bad)?).ok_or_else(bad)}
    fn check_row(s:&str,i:usize,r:&Row)->io::Result<()> {
        let mut t=s.split(' ');
        if t.next()!=Some("r")||nat(t.next())?!=i||!integer(t.next())?.eq(&r.rhs)
            ||nat(t.next())?!=r.terms.len(){return Err(bad())}
        for (&j,a) in &r.terms {
            if nat(t.next())?!=j||!integer(t.next())?.eq(a){return Err(bad())}
        }
        if t.next().is_some(){return Err(bad())}Ok(())
    }
    fn verify<R:BufRead>(root:&Root,mut r:R)->io::Result<usize>{
        let mut total=0;
        if line(&mut r,&mut total)?!=HEADER{return Err(bad())}
        for (i,row) in root.rows.iter().enumerate(){check_row(&line(&mut r,&mut total)?,i,row)?;}
        if !r.fill_buf()?.is_empty(){return Err(bad())}
        Ok(total)
    }
    pub fn run()->io::Result<()> {
        let root=target();
        let args:Vec<_>=std::env::args().collect();
        let bytes=match args.get(1).map(String::as_str){
            Some("export") if args.len()==2=>export(&root,io::BufWriter::new(io::stdout().lock()))?,
            Some("verify") if args.len()==2=>verify(&root,io::BufReader::new(io::stdin().lock()))?,
            _=>return Err(bad())
        };
        eprintln!("ROOT_TRANSPORT_OK rows={} variables={} bytes={}",root.rows.len(),root.n,bytes);
        Ok(())
    }
    #[test] fn transport_exact_roundtrip(){
        let root=target();
        let mut a=Vec::new();let n=export(&root,&mut a).unwrap();
        assert_eq!(n,a.len());assert_eq!(verify(&root,io::Cursor::new(&a)).unwrap(),n);
        let mut b=Vec::new();export(&root,&mut b).unwrap();assert_eq!(a,b);
        let last=a.pop().unwrap();assert_eq!(last,b'\n');
        assert!(verify(&root,io::Cursor::new(&a)).is_err());
        a.push(last);a.push(b'\n');assert!(verify(&root,io::Cursor::new(&a)).is_err());
        println!("all {} rows roundtrip; bytes={}",root.rows.len(),n);
    }
    #[test] fn transport_mutations(){
        let r=Row::unit(0,-2,-1);
        assert!(check_row("r 0 -1 1 0 -2",0,&r).is_ok());
        for badrow in ["r 0 -1 1 0 2","r 0 1 1 0 -2","r 1 -1 1 0 -2",
          "r 0 -1 1 1 -2","r 0 -1 0","r 0 -1 2 0 -2 0 -2",
          "r 0 -01 1 0 -2","r 0 -1 1 0 -2 extra"]{
            assert!(check_row(badrow,0,&r).is_err());
        }
        let mut n=0;let b=vec![b'x';LINE_CAP+1];
        assert!(line(&mut io::Cursor::new(&b),&mut n).is_err());
        let mut n=BYTE_CAP;assert!(line(&mut io::Cursor::new(b"x\n"),&mut n).is_err());
    }
}
fn main(){if let Err(e)=frozen::run(){eprintln!("UNRESOLVED {}",e);std::process::exit(2);}}
