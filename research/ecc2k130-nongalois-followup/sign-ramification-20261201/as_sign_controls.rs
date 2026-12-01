//! Exact finite-field and local-series regression controls for quadratic
//! Artin--Schreier sign quotients of y^2 + x*y = x^3 + 1 over F_2.
//! No external crates, floating-point calculations, random seeds, or key search.
//! Compile: rustc --edition=2021 -O as_sign_controls.rs -o as_sign_controls
//! Test:    rustc --edition=2021 -O --test as_sign_controls.rs -o as_sign_tests
#[cfg(test)]
use std::collections::BTreeMap;

#[derive(Clone, Copy, Debug)]
struct Field { degree: u32, modulus: u32 }

fn poly_degree(a: u32) -> u32 { 31 - a.leading_zeros() }
fn poly_rem(mut a: u32, b: u32) -> u32 {
    assert_ne!(b, 0);
    let db = poly_degree(b);
    while a != 0 && poly_degree(a) >= db { a ^= b << (poly_degree(a) - db); }
    a
}
fn poly_gcd(mut a: u32, mut b: u32) -> u32 {
    while b != 0 { let r = poly_rem(a, b); a = b; b = r; }
    a
}
impl Field {
    fn new(degree: u32) -> Self {
        assert!((1..=8).contains(&degree));
        for modulus in ((1 << degree) + 1..(1 << (degree + 1))).step_by(2) {
            let f = Self { degree, modulus };
            let x = poly_rem(2, modulus);
            let mut r = x;
            let mut irreducible = true;
            for i in 1..=degree {
                r = f.mul(r, r);
                if i <= degree / 2 && poly_gcd(r ^ x, modulus) != 1 { irreducible = false; break; }
            }
            if irreducible && r == x { return f; }
        }
        panic!("No irreducible polynomial found for degree {degree}");
    }
    fn order(self) -> u32 { 1 << self.degree }
    fn mul(self, mut a: u32, mut b: u32) -> u32 {
        let mut result = 0;
        while b != 0 {
            if b & 1 != 0 { result ^= a; }
            b >>= 1;
            a <<= 1;
            if a & self.order() != 0 { a ^= self.modulus; }
        }
        result
    }
    fn pow(self, mut a: u32, mut exponent: u32) -> u32 {
        let mut result = 1;
        while exponent != 0 {
            if exponent & 1 != 0 { result = self.mul(result, a); }
            exponent >>= 1;
            a = self.mul(a, a);
        }
        result
    }
    fn inv(self, a: u32) -> u32 { assert_ne!(a, 0); self.pow(a, self.order() - 2) }
    fn div(self, a: u32, b: u32) -> u32 { self.mul(a, self.inv(b)) }
    fn trace(self, mut a: u32) -> u32 {
        let mut result = 0;
        for _ in 0..self.degree { result ^= a; a = self.mul(a, a); }
        assert!(result <= 1);
        result
    }
    fn roots_as(self, value: u32) -> u64 { if self.trace(value) == 0 { 2 } else { 0 } }
    fn on_curve(self, x: u32, y: u32) -> bool {
        self.mul(y, y) ^ self.mul(x, y) == self.mul(self.mul(x, x), x) ^ 1
    }
}

#[derive(Clone, Copy, Debug)]
enum Cover { Pair, Single, DegreeTwo, Mixed, Unramified }
impl Cover {
    fn name(self) -> &'static str {
        match self {
            Self::Pair => "y_over_x",
            Self::Single => "y",
            Self::DegreeTwo => "y_over_h",
            Self::Mixed => "xy_over_h",
            Self::Unramified => "x",
        }
    }
    fn genus(self) -> i64 {
        match self { Self::Pair | Self::Single | Self::DegreeTwo => 3, Self::Mixed => 4, Self::Unramified => 1 }
    }
    fn count(self, field: Field, twist: u32) -> u64 {
        assert!(twist <= 1);
        // At O, y/x and xy/h reduce to jump 1, and y reduces to jump 3.
        // y/h is regular with value 0. x is locally AS-equivalent to a
        // regular function with value 0 (although x itself has pole order 2).
        let mut count = match self {
            Self::Pair | Self::Single | Self::Mixed => 1,
            Self::DegreeTwo | Self::Unramified => field.roots_as(twist),
        };
        for x in 0..field.order() {
            let h = field.mul(x, x) ^ x ^ 1;
            for y in 0..field.order() {
                if !field.on_curve(x, y) { continue; }
                let value = match self {
                    Self::Pair if x == 0 => { count += 1; continue; },
                    Self::Pair => field.div(y, x),
                    Self::Single => y,
                    Self::Unramified => x,
                    Self::DegreeTwo | Self::Mixed if h == 0 => {
                        // At h=0, E has y=0 and y=x. The numerator y
                        // cancels only at y=0; the regular value y/h=x.
                        assert!(y == 0 || y == x);
                        if y == x { count += 1; continue; }
                        match self { Self::DegreeTwo => x, _ => field.mul(x, x) }
                    },
                    Self::DegreeTwo => field.div(y, h),
                    Self::Mixed => field.div(field.mul(x, y), h),
                };
                count += field.roots_as(value ^ twist);
            }
        }
        count
    }
}
fn count_elliptic(field: Field) -> u64 {
    let mut count = 1;
    for x in 0..field.order() { for y in 0..field.order() { if field.on_curve(x, y) { count += 1; } } }
    count
}

#[cfg(test)]
type Series = Vec<u8>;
#[cfg(test)]
fn series_mul(a: &[u8], b: &[u8]) -> Series {
    assert_eq!(a.len(), b.len());
    let n = a.len();
    let mut result = vec![0; n];
    for i in 0..n { if a[i] != 0 { for j in 0..n-i { result[i+j] ^= b[j]; } } }
    result
}
#[cfg(test)]
fn series_shift(a: &[u8], shift: usize) -> Series {
    let mut result = vec![0; a.len()];
    if shift < a.len() { result[shift..].copy_from_slice(&a[..a.len()-shift]); }
    result
}
#[cfg(test)]
fn series_inv(a: &[u8]) -> Series {
    assert_eq!(a[0], 1);
    let mut result = vec![0; a.len()]; result[0] = 1;
    for n in 1..a.len() { for i in 1..=n { result[n] ^= a[i] & result[n-i]; } }
    result
}
#[cfg(test)]
fn series_derivative(a: &[u8]) -> Series {
    let mut result = vec![0; a.len()];
    for i in (1..a.len()).step_by(2) { result[i-1] = a[i]; }
    result
}
#[cfg(test)]
fn one_plus_t(n: usize) -> Series { let mut a = vec![0;n]; a[0]=1; a[1]=1; a }
#[cfg(test)]
fn local_infinity(n: usize) -> (Series, Series, Series) {
    // t=x/y, w=1/x. The curve equation is w(1+t)=t^2(1+w^3).
    let denominator_inverse = series_inv(&one_plus_t(n));
    let mut w = vec![0;n];
    for _ in 0..n {
        let mut rhs = series_mul(&series_mul(&w, &w), &w); rhs[0] ^= 1;
        let next = series_shift(&series_mul(&rhs, &denominator_inverse),2);
        if next == w { break; } w = next;
    }
    let mut one_plus_cube = series_mul(&series_mul(&w,&w),&w); one_plus_cube[0] ^= 1;
    assert_eq!(series_mul(&w,&one_plus_t(n)), series_shift(&one_plus_cube,2));
    let a = series_mul(&one_plus_t(n),&series_inv(&one_plus_cube)); // a=t^2*x.
    let omega = series_inv(&a); // omega = dt/(t^2*x).
    (w,a,omega)
}
#[cfg(test)]
fn local_two_torsion(n: usize) -> (Series, Series) {
    // v=y+1 is a uniformizer at T=(0,1). x(1+v)=v^2+x^3.
    let denominator_inverse = series_inv(&one_plus_t(n));
    let mut x = vec![0;n];
    for _ in 0..n {
        let mut rhs = series_mul(&series_mul(&x,&x),&x); rhs[2] ^= 1;
        let next = series_mul(&rhs,&denominator_inverse);
        if next == x { break; } x = next;
    }
    let mut rhs = series_mul(&series_mul(&x,&x),&x); rhs[2] ^= 1;
    assert_eq!(series_mul(&x,&one_plus_t(n)), rhs);
    let n2=n-2;
    let unit = x[2..].to_vec();
    assert_eq!(unit[0],1);
    let f_unit = series_mul(&one_plus_t(n2), &series_inv(&unit)); // y/x=v^-2*f_unit.
    let derivative=series_derivative(&x);
    let omega=series_mul(&derivative[2..], &series_inv(&unit));
    (f_unit, omega)
}
#[cfg(test)]
fn principal_part(unit: &[u8], shift: i32) -> BTreeMap<i32,u8> {
    let mut result=BTreeMap::new();
    for (i,&a) in unit.iter().enumerate() {
        let exponent=i as i32+shift;
        if exponent >= 0 { break; }
        if a != 0 { result.insert(exponent,a); }
    }
    result
}
#[cfg(test)]
fn reduced(mut part: BTreeMap<i32,u8>) -> BTreeMap<i32,u8> {
    loop {
        let even=part.keys().copied().find(|e| e%2==0);
        match even {
            Some(e) => {
                part.remove(&e);
                let half=e/2;
                if part.remove(&half).is_none() { part.insert(half,1); }
            },
            None => return part,
        }
    }
}
#[cfg(test)]
fn residue(part: &BTreeMap<i32,u8>, omega: &[u8]) -> u8 {
    let mut result=0;
    for (&exponent,&a) in part { result ^= a & omega[(-exponent-1) as usize]; }
    result
}
#[cfg(test)]
fn parity_counts(field: Field, jump: usize) -> [u64;2] {
    assert!(jump>0 && jump%2==1);
    let r=(jump+1)/2;
    // Any even omega coefficients are allowed here; omega_0=1 is fixed.
    // Only omega_{2i} enter reduced principal-part residues. For this
    // combinatorial control choose coefficient i mod q deterministically.
    let mut coefficients=vec![0;r]; coefficients[0]=1;
    for i in 1..r { coefficients[i]=(i as u32)%field.order(); }
    let mut counts=[0,0];
    let q=field.order() as u64;
    for encoded in 0..q.pow(r as u32) {
        let mut value=encoded; let mut res=0; let mut leading=0;
        for i in 0..r {
            let coefficient=(value%q) as u32; value/=q;
            res ^= field.mul(coefficient,coefficients[i]);
            if i==r-1 { leading=coefficient; }
        }
        if leading != 0 { counts[field.trace(res) as usize] += 1; }
    }
    counts
}

fn main() {
    println!("extension_degree,modulus,elliptic_points,cover,genus,points,constant_twist_points");
    for degree in 1..=8 {
        let field=Field::new(degree);
        let elliptic=count_elliptic(field);
        for cover in [Cover::Pair,Cover::Single,Cover::DegreeTwo,Cover::Mixed,Cover::Unramified] {
            println!("{},{:#x},{},{},{},{},{}",degree,field.modulus,elliptic,cover.name(),cover.genus(),cover.count(field,0),cover.count(field,1));
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn fields_and_as_trace_match_exhaustive_root_enumeration() {
        for degree in 1..=8 {
            let field=Field::new(degree);
            for a in 1..field.order() { assert_eq!(field.mul(a,field.inv(a)),1); }
            for value in 0..field.order() {
                let roots=(0..field.order()).filter(|&z| field.mul(z,z)^z==value).count() as u64;
                assert_eq!(field.roots_as(value),roots);
            }
        }
    }
    #[test]
    fn elliptic_counts_match_frobenius_recurrence() {
        let (mut previous2,mut previous1)=(2i64,-1i64);
        for degree in 1..=8 {
            let trace=if degree==1 {-1} else {-previous1-2*previous2};
            if degree>1 { previous2=previous1; previous1=trace; }
            assert_eq!(count_elliptic(Field::new(degree)) as i64,(1i64<<degree)+1-trace);
        }
    }
    #[test]
    fn rational_point_controls_and_twists() {
        let field=Field::new(1);
        for (cover,untwisted,twisted) in [(Cover::Pair,4,4),(Cover::Single,3,5),(Cover::DegreeTwo,4,4),(Cover::Mixed,5,3),(Cover::Unramified,4,4)] {
            assert_eq!(cover.count(field,0),untwisted,"{cover:?}");
            assert_eq!(cover.count(field,1),twisted,"{cover:?}");
        }
    }
    #[test]
    fn twist_identity_hasse_bounds_and_unramified_isogeny_control() {
        for degree in 1..=8 {
            let field=Field::new(degree);
            let e=count_elliptic(field);
            assert_eq!(Cover::Unramified.count(field,0),e);
            for cover in [Cover::Pair,Cover::Single,Cover::DegreeTwo,Cover::Mixed,Cover::Unramified] {
                let n=cover.count(field,0); let twist=cover.count(field,1);
                if degree%2==1 { assert_eq!(n+twist,2*e); } else { assert_eq!(n,twist); }
                let delta=n as i64-field.order() as i64-1;
                assert!(delta*delta<=4*cover.genus()*cover.genus()*field.order() as i64);
            }
        }
    }
    #[test]
    fn local_reductions_and_residues() {
        let (_w,a,omega)=local_infinity(264);
        assert_eq!(&a[..4],&[1,1,0,0]);
        let y=reduced(principal_part(&a,-3));
        assert_eq!(y,BTreeMap::from([(-3,1),(-1,1)]));
        assert_eq!(residue(&y,&omega),0);
        let x=reduced(principal_part(&a,-2)); assert!(x.is_empty());
        let simple=BTreeMap::from([(-1,1)]);
        assert_eq!(residue(&simple,&omega),1);
        let (f_at_t,omega_at_t)=local_two_torsion(24);
        assert_eq!(&f_at_t[..2],&[1,0]);
        assert_eq!(principal_part(&f_at_t,-2),BTreeMap::from([(-2,1)]));
        let reduced_at_t=reduced(principal_part(&f_at_t,-2));
        assert_eq!(reduced_at_t,simple);
        assert_eq!(residue(&reduced_at_t,&omega_at_t),1);
        // The two branch residues of y/x cancel globally.
        assert_eq!(residue(&simple,&omega)^residue(&reduced_at_t,&omega_at_t),0);
    }
    #[test]
    fn cartier_invariance_and_as_residue_invariance_through_budget() {
        let (_,_,omega)=local_infinity(264);
        for i in 0..131 { assert_eq!(omega[2*i+1],omega[i]); }
        for pole in 1..=130 {
            let wp=BTreeMap::from([(-2*pole,1),(-pole,1)]);
            assert_eq!(residue(&wp,&omega),0,"pole {pole}");
        }
    }
    #[test]
    fn exact_local_parity_counts() {
        for degree in 1..=4 {
            let f=Field::new(degree); let q=f.order() as u64;
            assert_eq!(parity_counts(f,1),[q/2-1,q/2]);
            for jump in [3,5] {
                let r=(jump+1)/2;
                let half=(q-1)*q.pow((r-1) as u32)/2;
                assert_eq!(parity_counts(f,jump),[half,half]);
            }
        }
    }
    #[test]
    fn degree_two_and_mixed_residue_controls() {
        let f=Field::new(2); let alpha=2;
        assert_eq!(f.mul(alpha,alpha)^alpha^1,0);
        assert_eq!(f.trace(1),0); // y/h alone: degree-two branch residue 1.
        assert_eq!(f.trace(alpha),1); // xy/h: cancels residue 1 at O.
        assert_eq!(1^f.trace(alpha),0);
        for x in [alpha,alpha^1] {
            assert!(f.on_curve(x,0)); assert!(f.on_curve(x,x));
        }
    }
    #[test]
    fn zeta_function_equation_and_elliptic_factor() {
        for cover in [Cover::Pair,Cover::Single,Cover::DegreeTwo,Cover::Mixed,Cover::Unramified] {
            let g=cover.genus() as usize;
            let mut traces=vec![0i128;2*g+1];
            let mut coefficients=vec![0i128;2*g+1]; coefficients[0]=1;
            for n in 1..=2*g {
                traces[n]=(1i128<<n)+1-cover.count(Field::new(n as u32),0) as i128;
                let numerator=-(1..=n).map(|i|traces[i]*coefficients[n-i]).sum::<i128>();
                assert_eq!(numerator%n as i128,0);
                coefficients[n]=numerator/n as i128;
            }
            for i in 0..=g { assert_eq!(coefficients[2*g-i],(1i128<<(g-i))*coefficients[i]); }
            // L_E(T)=1+T+2T^2 must divide L_D(T) for each separable map D->E.
            let mut quotient=vec![0i128;2*g-1];
            for n in 0..quotient.len() {
                quotient[n]=coefficients[n];
                if n>0 { quotient[n]-=quotient[n-1]; }
                if n>1 { quotient[n]-=2*quotient[n-2]; }
            }
            let mut product=vec![0i128;2*g+1];
            for (i,&a) in quotient.iter().enumerate() { product[i]+=a; product[i+1]+=a; product[i+2]+=2*a; }
            assert_eq!(product,coefficients);
            println!("zeta {} L_D={:?} quotient_by_L_E={:?}",cover.name(),coefficients,quotient);
        }
    }
    #[test]
    fn all_genera_family_through_full_different_budget() {
        let (_,a,omega)=local_infinity(264);
        // f_g=x^(g-3)*y=t^(-(2g-3))*a^(g-2), a=t^2*x.
        // The numerator is polynomial in x,y, so O is its only pole.
        let mut a_power=a.clone();
        let mut checked=0;
        for genus in 3..=131 {
            let pole=2*genus-3;
            let part=reduced(principal_part(&a_power,-pole));
            assert_eq!(part.first_key_value(),Some((&-pole,&1)),"genus {genus}");
            assert!(part.keys().all(|e|e%2!=0));
            assert_eq!(residue(&part,&omega),0,"genus {genus}");
            let different=pole+1;
            assert_eq!(different,2*genus-2);
            assert!(different<=260);
            checked+=1;
            if genus<131 { a_power=series_mul(&a_power,&a); }
        }
        assert_eq!(checked,129);
        println!("all-genera family: 129 cases, genera 3..=131, odd jumps 3..=259, different 4..=260, zero reduced residues");
    }
    #[test]
    fn global_principal_part_counts_match_product_formula() {
        // Counts concern prescribed principal parts only, not isomorphism
        // classes of covers or realizations of an S_n extension.
        // Coefficient compatibility is distinct from the availability of
        // actual closed places on this particular elliptic curve.
        let mut closed_places=[0u64;9];
        for degree in 1..=8 {
            let points=count_elliptic(Field::new(degree as u32));
            let proper_divisor_points=(1..degree)
                .filter(|d|degree%d==0)
                .map(|d|d as u64*closed_places[d])
                .sum::<u64>();
            assert!(points>=proper_divisor_points);
            assert_eq!((points-proper_divisor_points)%degree as u64,0);
            closed_places[degree]=(points-proper_divisor_points)/degree as u64;
        }
        assert_eq!(&closed_places[1..=3],&[4,2,0]);
        println!("closed-place counts B_1..B_8={:?}",&closed_places[1..]);
        let profiles: &[&[(u32,usize)]]=&[
            &[(1,1)],
            &[(1,1),(1,1)],
            &[(1,1),(1,1),(1,1)],
            &[(1,1),(1,1),(1,1),(1,1)],
            &[(2,1)],
            &[(1,1),(2,1)],
            &[(1,3)],
            &[(1,5)],
            &[(1,1),(1,3)],
            &[(2,3)],
            &[(3,1)],
            &[(2,1),(3,1)],
            &[(1,1),(2,1),(1,5)],
        ];
        let (mut available_profiles,mut unavailable_profiles)=(0,0);
        for profile in profiles {
            let mut convolved=[1u128,0u128];
            let mut product_total=1i128;
            let mut product_difference=1i128;
            for &(degree,jump) in *profile {
                let local=parity_counts(Field::new(degree),jump);
                convolved=[
                    convolved[0]*local[0] as u128+convolved[1]*local[1] as u128,
                    convolved[0]*local[1] as u128+convolved[1]*local[0] as u128,
                ];
                // Closed local formula, independent of parity_counts' loop.
                let q=1i128<<degree;
                let total=(q-1)*q.pow(((jump-1)/2) as u32);
                let difference=if jump==1 {-1} else {0};
                product_total*=total;
                product_difference*=difference;
            }
            let numerator=product_total+product_difference;
            assert_eq!(numerator%2,0);
            assert_eq!(convolved[0],(numerator/2) as u128,"profile {profile:?}");
            assert_eq!(convolved[0]+convolved[1],product_total as u128);
            let only_rational_simple=profile.iter().all(|&(d,m)|d==1 && m==1);
            let excluded=only_rational_simple && profile.len()%2==1;
            assert_eq!(convolved[0]==0,excluded,"profile {profile:?}");
            let mut requested_places=[0u64;9];
            for &(degree,_) in *profile { requested_places[degree as usize]+=1; }
            let places_available=(1..=8).all(|d|requested_places[d]<=closed_places[d]);
            // The degree-three examples deliberately test unavailable-place
            // profiles: E(F_8)=E(F_2) and hence B_3=0.
            assert_eq!(places_available,!profile.iter().any(|&(d,_)|d==3));
            if places_available { available_profiles+=1; } else { unavailable_profiles+=1; }
            println!("abstract principal-part profile {:?}: coefficient-compatible={}, coefficient-incompatible={}, places-available={}",profile,convolved[0],convolved[1],places_available);
        }
        assert_eq!((available_profiles,unavailable_profiles),(11,2));
        println!("profile availability: 13 abstract coefficient checks, 11 profiles have available closed places, 2 degree-three negative availability controls");
    }
}
