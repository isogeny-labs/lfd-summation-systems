// Conditional (3,7) exact magnitude-histogram intersection; no vector witness.
// Existing manifest, inputs and comparators unchanged. Deterministic, no RNG.
mod packed_source {
    include!("2026-12-20-jacobian-newton-energy-coverage.rs");
    pub fn evaluate(e:u64,cap4:u64)->bool {
        let mut lower=Nat::one(); lower.mul(ELL); lower.times_pow(131,7);
        packed(65,393,917*e,cap4.min(917*e),&lower).0
    }
}
mod joint {
    include!("2026-12-20-jacobian-joint-energy-coverage.rs");
    // Independent signed sum via a reachable-set DP, no modular relaxation.
    fn sum_dp(e:u64,u:u64,v:u64)->bool {
        let mut sums=std::collections::BTreeSet::from([0i64]);
        for (n,w) in [(e-u,1),(u,3),(v,2)] {
            for _ in 0..n {
                sums=sums.iter().flat_map(|&s|[s-w,s+w]).collect();
            }
        }
        sums.contains(&-3)
    }
    fn sum_exact(e:u64,u:u64,v:u64)->bool {
        for p in 0..=e-u { for q in 0..=u { for r in 0..=v {
            if e as i64+2*u as i64+2*v as i64-2*p as i64-6*q as i64-4*r as i64 == -3 {return true;}
        }}}
        false
    }
    // Cauchy + AM-GM: sum(b_i^2/a_i^2) >= q4^2/(cap4*qa4).
    // Product(1-b_i^2/a_i^2) <= ((n*cap4*qa4-q4^2)/(n*cap4*qa4))^n.
    // Multiply with the inherited downward-root variance upper bound for prod(a_i)^2.
    fn coupled_cut(n:u64,s:u64,qa4:u64,q4:u64,cap4:u64,lower:&Nat)->bool {
        assert!(n>=2 && cap4>0 && qa4>0);
        let den=n.checked_mul(cap4).unwrap().checked_mul(qa4).unwrap();
        let loss=q4.checked_mul(q4).unwrap();
        if loss>=den || qa4 as u128 >= (s as u128).pow(2) {return true;}
        let num=den-loss;
        let nq=n as u128*qa4 as u128;let s2=(s as u128).pow(2);
        let t=if nq<=s2{0}else{floor_sqrt_ratio((nq-s2)*(SCALE as u128).pow(2),(n-1) as u128)};
        let a=s*SCALE-t;let b=s*SCALE+(n-1)*t;
        let mut lhs=Nat::one();lhs.times_pow(a,2*(n-1));lhs.times_pow(b,2);lhs.times_pow(num,n);
        let mut rhs=lower.clone();rhs.times_pow(n*SCALE,2*n);rhs.times_pow(2,2*n);rhs.times_pow(den,n);
        lhs.cmp(&rhs)==Ordering::Less
    }
    #[test]
    fn unsaturated_controls(){
        assert_eq!(d_min(7),2);
        for e in 1..=9 {for u in 0..=e {for v in 0..=8 {
            assert_eq!(sum_dp(e,u,v),sum_exact(e,u,v));
        }}}
        // Exact equality: a=(2,2), b=(1,1); determinant 9.
        // s=8, qa4=32, q4=8, cap4=4. Increasing norm to 10 must cut.
        let mut nine=Nat::one();nine.mul(9);
        let mut ten=Nat::one();ten.mul(10);
        assert!(!coupled_cut(2,8,32,8,4,&nine));
        assert!(coupled_cut(2,8,32,8,4,&ten));
        // A relaxed larger cap must not spuriously exclude the same equality.
        assert!(!coupled_cut(2,8,32,8,8,&nine));
        assert!(coupled_cut(2,8,32,32,16,&Nat::one()));
    }
    #[test]
    fn unsaturated_trace(){
        let l=lower(7); let dm=d_min(7);
        for (e,cap4,expected_prior) in [(7u64,1256u64,386usize),(9,2122,442)] {
            let floor=7*e-18+4*dm;
            let cap_cut=super::packed_source::evaluate(e,cap4);
            assert!(!cap_cut);
            let(mut prior,mut raw,mut row,mut var,mut ratio,mut coupled,mut survive)=(0usize,0usize,0usize,0usize,0usize,0usize,0usize);
            for u in 0..=e {for v in 0..=65-e {
                let a=e+8*u+4*v;
                if a<floor {continue;}
                if u==0 {raw+=1;}
                let exact=sum_exact(e,u,v);
                if u==0 {assert_eq!(exact,sum_dp(e,u,v));}
                if !exact{continue;}
                if u==0{row+=1;}
                let h=(3+e+2*u+2*v)/2;
                assert!(h>=7);
                let d=(18+a-7*e)/4;
                assert!(d>=dm);
                let vcut=variance_cut(130,393,131*(7*e+2*d),1,1,1,&l);
                let rcut=variance_cut(65,393,131*(18+a),2,18+a-7*e,18+a,&l);
                if !vcut&&!rcut{prior+=1;}
                if u!=0{continue;}
                assert!(a<=260-3*e);
                let ccut=if vcut||rcut{false}else{coupled_cut(65,393,131*(18+a),917*e,cap4,&l)};
                let disposition=if vcut{var+=1;"variance"}else if rcut{ratio+=1;"ratio"}else if ccut{coupled+=1;"cauchy"}else{survive+=1;"unresolved"};
                println!("unsaturated-case e={e} v={v} EA={a} D={d} disposition={disposition}");
            }}
            assert_eq!(prior,expected_prior);
            assert_eq!(raw,if e==7{51}else{46});
            assert_eq!(row,raw);assert_eq!(row,var+ratio+coupled+survive);
            println!("unsaturated-summary e={e} prior={prior} raw={raw} row={row} variance={var} ratio={ratio} cauchy={coupled} survive={survive} energy_excluded={}",survive==0);
        }
    }
}
