//! Add to the previous quadratic-kernel crate with `mod valuation;`.
//! No degree certification here. A cap is censoring, not nonexistence.
use crate::{Q, member, divide_f_minus_one};

#[derive(Debug, PartialEq, Eq)]
pub enum Outcome {
    Outside { valuation: usize, numerator: Vec<Q> },
    Censored { divisions: usize, numerator: Vec<Q> },
    InvalidInput,
    InvalidQuotient,
}

pub fn strip_target_kernel(mut n: Vec<Q>, cap: usize) -> Outcome {
    if !member(&n) || n.iter().all(|x| *x == Q::int(0)) {
        return Outcome::InvalidInput;
    }
    for divisions in 0..=cap {
        match divide_f_minus_one(&n) {
            None => return Outcome::Outside { valuation: divisions, numerator: n },
            Some(next) => {
                if !member(&next) || next.iter().all(|x| *x == Q::int(0)) {
                    return Outcome::InvalidQuotient;
                }
                if divisions == cap {
                    return Outcome::Censored { divisions, numerator: n };
                }
                n = next;
            }
        }
    }
    unreachable!()
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::{f_minus_one, eval_target};
    use num_bigint::BigInt as Z;

    fn integral_one() -> Vec<Q> {
        let mut n = vec![Q::int(0); 130];
        n[0] = Q::int(263);
        n
    }
    fn fractional_one() -> Vec<Q> {
        let mut u = 1i64;
        let v: Vec<_> = (0..130).map(|_| {
            let x = Q::pair(u, 62*u%263);
            u = (1+18*u)%263;
            x
        }).collect();
        let mut n = f_minus_one(&v);
        n[0] = n[0].add(&Q::int(263));
        n
    }
    fn check_family(base: Vec<Q>) {
        let r = Z::parse_bytes(b"680564733841876926932320129493409985129",10).unwrap();
        let a = Z::parse_bytes(b"196511074115861092422032515080945363956",10).unwrap();
        let z = Z::parse_bytes(b"242026829863007917255143807206232310586",10).unwrap();
        assert!(member(&base));
        assert_eq!(eval_target(&base,&a,&z,&r), Z::from(263));
        let mut n = base.clone();
        for j in 0..=5 {
            assert_eq!(strip_target_kernel(n.clone(),5),
                Outcome::Outside { valuation:j, numerator:base.clone() });
            n = f_minus_one(&n);
        }
        assert_eq!(strip_target_kernel(n,5),
            Outcome::Censored { divisions:5, numerator:f_minus_one(&base) });
    }
    #[test] fn integral_and_fractional_valuation_families() {
        check_family(integral_one());
        check_family(fractional_one());
    }
    #[test] fn zero_and_corrupted_input() {
        assert_eq!(strip_target_kernel(vec![Q::int(0);130],5),Outcome::InvalidInput);
        let mut n = fractional_one();
        n[1] = n[1].add(&Q::int(1));
        assert_eq!(strip_target_kernel(n,5),Outcome::InvalidInput);
    }
}
