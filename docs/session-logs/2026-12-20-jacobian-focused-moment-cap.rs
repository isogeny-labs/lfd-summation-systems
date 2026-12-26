// Focused (3,7) overlay; existing manifest and exact checkers unmodified.
// Deterministic; no RNG, solver, or assertion of full moment feasibility.
mod packed_source {
    include!("2026-12-20-jacobian-newton-energy-coverage.rs");
    pub fn evaluate(e:u64,cap4:u64)->bool {
        let mut lower=Nat::one();lower.mul(ELL);lower.times_pow(131,7);
        packed(65,393,917*e,cap4.min(917*e),&lower).0
    }
}
mod joint {
    include!("2026-12-20-jacobian-joint-energy-coverage.rs");
    // Exact occupancy of signed C for given absolute-value histogram.
    // B signs and index assignments are not enumerated by this test.
    fn exact_sum(e:u64,u:u64,v:u64)->bool {
        for p in 0..=e-u {for q in 0..=u {for r in 0..=v {
            let s=e as i64+2*u as i64+2*v as i64
                -2*p as i64-6*q as i64-4*r as i64;
            if s == -3 {return true;}
        }}}
        false
    }
    // 4 times the imaginary Fourier square cap, rounded upwards.
    // For odd e<=17, distinct signed support and B first moment zero:
    // sum sine <= e - 4e(e^2-1)/(3*131^2) - 1/e.
    fn moment_cap4(e:u64)->u64 {
        assert!(e%2==1 && (7..=17).contains(&e));
        let e=e as u128;let t=3*131u128.pow(2)*e;
        let loss=4*e*e*(e*e-1)+3*131u128.pow(2);
        assert!(loss<t); // bound >= e-1, covers any negative sine term
        let a=e*t-loss;
        ((28*a*a+t*t-1)/(t*t)) as u64
    }
    #[test]
    fn focused_controls() {
        assert!(exact_sum(7,0,0));
        assert!(!exact_sum(7,6,0));
        assert!(exact_sum(7,7,0));
        assert!(exact_sum(7,6,1));
        assert_eq!(d_min(7),2);
        for e in [7,9,11,17] {
            assert!(moment_cap4(e)<28*e*e);
            assert!(!super::packed_source::evaluate(e,28*e*e));
        }
    }
    #[test]
    fn focused_trace() {
        let l=lower(7);let dm=d_min(7);assert_eq!(dm,2);
        let dp=occupancy(3,65);
        let mut seen=Vec::new();
        let mut new_cut=0;
        for e in (7u64..=65).step_by(2) {
            let floor=7*e-18+4*dm;
            let u0=dp[e as usize][5];
            if (u0 as i64)<floor as i64 {continue;}
            if variance_cut(130,393,131*(7*e+2*dm),1,1,1,&l) {break;}
            if variance_cut(65,393,131*(18+floor),2,18+u0 as u64-7*e,18+u0 as u64,&l){continue;}
            if previous::cut(3,7,e) {if e>=33 {break;} continue;}
            seen.push(e);
            assert_eq!(u0 as u64,260+5*e);
            let cap=moment_cap4(e);
            let cap_cut=super::packed_source::evaluate(e,cap);
            let(mut occ,mut exact,mut full_moment,mut var,mut ratio,mut remain)=(0,0,0,0,0,0);
            let(mut min_a,mut max_a)=(u64::MAX,0);
            for u in 0..=e {for v in 0..=65-e {
                let a=e+8*u+4*v;
                if a<floor {continue;}
                occ+=1;
                if !exact_sum(e,u,v){continue;}
                exact+=1;min_a=min_a.min(a);max_a=max_a.max(a);
                let h=(3+e+2*u+2*v)/2;
                if h<7{continue;} // joint Newton signed-measure necessary test
                full_moment+=1;
                let d=(18+a-7*e)/4;
                assert!(d>=dm);
                if variance_cut(130,393,131*(7*e+2*d),1,1,1,&l){var+=1;continue;}
                if variance_cut(65,393,131*(18+a),2,18+a-7*e,18+a,&l){ratio+=1;continue;}
                remain+=1;
            }}
            assert!(occ>=exact && exact>=full_moment);
            assert_eq!(full_moment,var+ratio+remain);
            if cap_cut||remain==0{new_cut+=1;}
            println!("focused E={e} EA_floor={floor} EA_min={min_a} EA_max={max_a} old_cap4={} new_cap4={cap} cap_cut={cap_cut} histograms={occ} exact_row={exact} joint_newton={full_moment} variance_cut={var} ratio_cut={ratio} retained_before_cap={remain}",28*e*e);
        }
        assert_eq!(seen,vec![7,9,11,17]); // previous terminal Newton and joint receipts
        println!("focused-summary energies={} strict_energy_cuts={new_cut} unresolved_energy_values={} branch_excluded={}",seen.len(),seen.len()-new_cut,new_cut==seen.len());
    }
}
