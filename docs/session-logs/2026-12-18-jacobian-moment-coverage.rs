// Independent arithmetic replay of frozen moment coverage, collision and moment rows.
// Rust 1.85.1, inherited GMP ABI. No solver or new generator.
include!("2026-12-18-jacobian-exact-feasibility-kernel.rs");
const MANIFEST: &str = include_str!("2026-12-18-jacobian-moment-coverage.txt");
fn coverage_pow(a:i64,n:usize)->Z {
    let mut p=Z::n(1);
    for _ in 0..n { p=p.mul(&Z::n(a)); }
    p
}
fn coverage_excluded(d:i64,k:usize)->bool {
    coverage_pow(131,k).mul(&Z::n(ELL)).mul(&coverage_pow(130,130))
        .cmp(&coverage_pow(131*d,130))==Ordering::Greater
}
fn coverage_text()->String {
    let mut s=String::from("jacobian-moment-coverage/v1\nkernel_blob 0a747e96888806b81562fbba94c8f6538e7f8750\ncutoff_proof_blob 6df2f993730231d426c82dfe8c1af6012dd9cc47\nmoment_proof_blob a62e5ab0560709a7c7fe2a6c0136477101c1edc1\ndyadic_table_sha256 f0bef32a46e15cc0e5e4561f3eea90a15798c9eb13ddc7aec7bf0843348f888c\nell 146505763881528721\nbranch_order d=3..11,k=1..129_step2\nclassification k<=max:unresolved;k>max:conditional_norm_exclusion\n# d max retained excluded\n");
    let mut total=0;
    for d in 3..=11 {
        let mut max=0;
        let mut count=0;
        let mut seen_closed=false;
        for k in (1..=129).step_by(2) {
            if coverage_excluded(d,k) {seen_closed=true;}
            else {assert!(!seen_closed);max=k;count+=1;}
        }
        total+=count;
        s+=&format!("{d} {max} {count} {}\n",65-count);
    }
    s+=&format!("total {total} {}\nsolver_certified 0\n",585-total);
    s
}
#[test] fn coverage_manifest_exact() {
    assert_eq!(coverage_text(),MANIFEST);
    assert!(!coverage_excluded(3,21));
    assert!(coverage_excluded(3,23));
    assert!(!coverage_excluded(11,55));
    assert!(coverage_excluded(11,57));
    assert_ne!(coverage_text(),MANIFEST.replace("3 21 11 54","3 23 12 53"));
    assert_ne!(coverage_text(),MANIFEST.replace("solver_certified 0","solver_certified 1"));
    println!("{}",coverage_text());
}
fn cov_mod(v:i128)->i64 {v.rem_euclid(ELL as i128) as i64}
fn cov_half(v:i64)->i64 {cov_mod(v as i128*((ELL+1)/2) as i128)}
fn cov_step(s:i64,a:i64,b:i64)->i64 {cov_mod(s as i128*b as i128-a as i128)}
fn cov_at(s:i64,t0:i64,t1:i64,n:usize)->i64 {
    let (mut a,mut b)=(t0,t1);
    for _ in 0..n { (a,b)=(b,cov_step(s,a,b)); }
    a
}
fn cov_collision()->Vec<(i64,i64)> {
    // r=bar(alpha)/alpha. Tr(r)=-3/2, Tr(alpha*r^-1)=5/2.
    // z=r^66. All sequences follow the scalar trace recurrence.
    let s=cov_half(-3);
    let ztrace=cov_at(s,2,s,66);
    let e1=cov_at(s,ELL-1,cov_half(5),66);
    (1..=65).map(|j|(cov_at(ztrace,2,ztrace,j),
                        cov_at(ztrace,ELL-1,e1,j))).collect()
}
fn cov_pow131(mut a:usize,mut n:usize)->i64 {
    let mut b=1;
    while n>0 {if n%2==1{b=b*a%131;}a=a*a%131;n/=2;}
    b as i64
}
fn cov_assert_row(actual:&Row,expected:&Row) {
    assert!(actual.rhs.eq(&expected.rhs));
    assert_eq!(actual.terms.len(),expected.terms.len());
    for (i,v) in &expected.terms {assert!(actual.terms.get(i).unwrap().eq(v));}
}
#[test] fn coverage_collision_and_moment_rows() {
    let c=cov_collision();
    assert_eq!(c,collision::coefficients());
    let t=archived_table();
    let r=roots(3,129,&t); // audit even the analytically excluded endpoint
    let start=2*r.n+390;
    let mut col=Row::empty(-3);
    for (j,(a,b)) in c.into_iter().enumerate() {
        col.add(2*j,Z::n(a));col.add(2*j+1,Z::n(b));
    }
    col.add(130,Z::n(-ELL));
    cov_assert_row(&r.rows[start+2],&col.negative());
    cov_assert_row(&r.rows[start+3],&col);
    for k in 1..=129 {
        let mut row=Row::empty(0);
        for j in 1..=65 {
            let v=cov_pow131(j,k);
            assert_eq!(v,pow131(j,k));
            if k%2==0{row.add(2*(j-1),Z::n(2*v));row.add(2*(j-1)+1,Z::n(-v));}
            else{row.add(2*(j-1)+1,Z::n(v));}
        }
        row.add(130+k,Z::n(-131));
        if k==129{row.add(r.n-1,Z::n(-1));}
        let i=start+4+2*(k-1);
        cov_assert_row(&r.rows[i],&row.negative());
        cov_assert_row(&r.rows[i+1],&row);
    }
    // Negative control: the collision constant must not be dropped.
    let mut wrong=col.clone();wrong.rhs=Z::n(0);
    assert!(!wrong.rhs.eq(&r.rows[start+3].rhs));
    println!("collision_pairs=65 moment_coefficients=8385 signed_moment_rows=258");
}
