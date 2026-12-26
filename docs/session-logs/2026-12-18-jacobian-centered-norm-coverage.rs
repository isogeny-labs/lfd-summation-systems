// Deterministic analytic coverage extension; frozen root/coverage v1 unchanged.
// Rust 1.85.1, existing GMP ABI. No solver, RNG, or target matrix evaluation.
include!("2026-12-18-jacobian-moment-coverage.rs");
const CENTER_MANIFEST:&str=include_str!("2026-12-18-jacobian-centered-norm-coverage.txt");
fn centered_excluded(d:i64,k:usize)->bool{
    assert!((3..=11).contains(&d)&&k>=1&&k<=129&&k%2==1);
    let t=2*131*d; let s=130-d;
    let num=131*d*(t*t-s*s);
    let den=130*t*t;
    coverage_pow(131,k).mul(&Z::n(ELL)).mul(&coverage_pow(den,130))
        .cmp(&coverage_pow(num,130))==Ordering::Greater
}
fn centered_manifest()->String{
    let mut s=String::from("jacobian-centered-norm-coverage/v1\nparent_coverage_blob 7e1c591510b5a1b28b785f0ae47746ee5a7674bd\nkernel_blob 0a747e96888806b81562fbba94c8f6538e7f8750\nbranch_order d=3..11,k=1..129_step2\n# d max retained excluded\n");
    let (mut total,mut extra)=(0,vec![]);
    for d in 3..=11{
        let (mut max,mut count,mut closed)=(0,0,false);
        for k in (1..=129).step_by(2){
            let old=coverage_excluded(d,k);
            let new=centered_excluded(d,k);
            assert!(!old||new);
            if new{closed=true;if !old{extra.push((d,k));}}
            else{assert!(!closed);max=k;count+=1;}
        }
        total+=count;
        s+=&format!("{d} {max} {count} {}\n",65-count);
    }
    assert_eq!(extra,vec![(3,21),(4,29),(5,35)]);
    s+=&format!("total {total} {}\nsolver_certified 0\n",585-total);
    s
}
#[test] fn centered_coverage_exact(){
    assert_eq!(coverage_text(),MANIFEST);
    assert_eq!(centered_manifest(),CENTER_MANIFEST);
    for (d,k) in [(3,21),(4,29),(5,35)]{
        assert!(!coverage_excluded(d,k));
        assert!(centered_excluded(d,k));
        assert!(!centered_excluded(d,k-2));
    }
    assert!(!centered_excluded(11,55));
    assert!(centered_excluded(11,57));
    assert_ne!(centered_manifest(),CENTER_MANIFEST.replace("3 19 10 55","3 21 11 54"));
    println!("{}",centered_manifest());
}
