// Deterministic tiny controls only; reuses the unchanged qualified root matcher.
// No target root is loaded and no solver is dispatched.
mod root {
    include!("2026-12-19-jacobian-vipr-direct-root.rs");
    pub fn check(path:&str, control:&str) -> Result<(),Box<dyn std::error::Error>> {
        let cert=read_bounded(path)?;
        let row=|a:&str,b:&str| Row{rhs:b.into(),terms:vec![(0,a.into())]};
        let rows=match control {
            "rounding"=>HashSet::from([row("2","-3"),row("-3","4")]),
            "feasible"=>HashSet::from([row("1","-1"),row("-1","1")]),
            _=>return Err("unknown control".into())
        };
        authenticate(&cert,1,3,&rows)?;
        Ok(())
    }
}
fn main(){
    let a:Vec<_>=std::env::args().collect();
    if a.len()!=3 {std::process::exit(2)}
    match root::check(&a[1],&a[2]) {
        Ok(())=>println!("ROOT_MATCH_ONLY"),
        Err(e)=>{eprintln!("ROOT_REJECT: {e}");std::process::exit(2)}
    }
}
