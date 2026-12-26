// Exact discriminant coverage replay; deterministic, no RNG or solver.
// Rust 1.85.1, inherited GMP ABI. Never use Z::dec on large integers.
include!("2026-12-18-jacobian-centered-norm-coverage.rs");
const DISC_MANIFEST:&str=include_str!("2026-12-18-jacobian-discriminant-coverage.txt");
fn disc_pow(a:i64,mut n:usize)->Z {
    let mut b=Z::n(a); let mut p=Z::n(1);
    while n>0 {if n%2==1 {p=p.mul(&b);} n/=2; if n>0 {b=b.mul(&b);}}
    p
}
fn disc_survives(d:i64,k:usize,r:usize)->bool {
    assert!((3..=11).contains(&d)&&k>=1&&k<=129&&k%2==1);
    assert!(130%r==0&&k%r==0);
    let m=130/r; let n=m*(m-1);
    let mut c=disc_pow(m as i64,m);
    for j in 1..m {c=c.mul(&disc_pow(j as i64,2*j));}
    let lhs=disc_pow(131,(k*n+129)/130).mul(&disc_pow((r*n) as i64,n));
    let rhs=disc_pow(131*d,n).mul(&c);
    // Separate analytic comparison, not an input to the 4096-bit proof kernel.
    assert!(bits(&lhs)<=1_048_576&&bits(&rhs)<=1_048_576);
    lhs.le(&rhs)
}
fn disc_manifest()->String {
    let mut s=String::from("jacobian-discriminant-coverage/v1\nparent_coverage_blob 59dcc0f83da3f8c626c230f732e8222ad2e009f2\ncutoff_proof_blob 5ee4d71ee9a5f9f8fc51849da2ee68cab64c0be2\nbranch_order d=3..11,k=1..129_step2\n# d k centered_retained discriminant_surviving_r trace_surviving_r\n");
    let(mut raw,mut filtered,mut prior)=(0,0,0);
    let mut per_degree=vec![];
    for d in 3..=11 {
        let mut kept=0;
        for k in (1..=129).step_by(2) {
            let centered=!centered_excluded(d,k);
            let allowed:Vec<usize>=(1..=130).filter(|&r|130%r==0&&k%r==0).collect();
            let pass:Vec<_>=allowed.into_iter().filter(|&r|disc_survives(d,k,r)).collect();
            let trace:Vec<_>=pass.iter().copied().filter(|&r|131*d%r as i64==0).collect();
            let fmt=|v:&[usize]|if v.is_empty(){"-".to_string()}else{v.iter().map(|r|r.to_string()).collect::<Vec<_>>().join(",")};
            s+=&format!("{d} {k} {} {} {}\n",if centered{1}else{0},fmt(&pass),fmt(&trace));
            if centered {prior+=1;if !pass.is_empty(){raw+=1;} if !trace.is_empty(){filtered+=1;kept+=1;}}
        }
        per_degree.push(kept);
    }
    assert_eq!(prior,187);assert_eq!(raw,173);assert_eq!(filtered,170);
    assert_eq!(per_degree,vec![9,12,15,18,20,22,23,25,26]);
    s+=&format!("total {filtered} {}\nraw_discriminant_retained {raw}\nsolver_certified 0\n",585-filtered);
    s
}
#[test] fn discriminant_coverage_exact(){
    assert_eq!(centered_manifest(),CENTER_MANIFEST);
    assert_eq!(disc_manifest(),DISC_MANIFEST);
    assert!(!disc_survives(3,19,1));assert!(disc_survives(3,17,1));
    assert!(!disc_survives(4,25,1));assert!(disc_survives(4,25,5));assert_ne!(131*4%5,0);
    assert!(!disc_survives(6,39,1));assert!(disc_survives(6,39,13));assert_ne!(131*6%13,0);
    assert!(!disc_survives(8,45,1));assert!(disc_survives(8,45,5));assert_ne!(131*8%5,0);
    assert_ne!(disc_manifest(),DISC_MANIFEST.replace("total 170 415","total 171 414"));
    assert!(disc_pow(2,2).eq(&Z::n(4)));
    assert!(disc_pow(3,3).mul(&disc_pow(2,4)).eq(&Z::n(432)));
    println!("branches=585 raw_retained=173 trace_retained=170 conditional_excluded=415 solver_certified=0");
}
