//! Exhaustive Artin-Schreier model screen for the dimension-two control.
//! A matching Weil polynomial is not an isomorphism or map to the divisor.

#[derive(Clone, Copy)]
struct Field {
    degree: u32,
    modulus: u8,
}

impl Field {
    fn size(self) -> u8 {
        1 << self.degree
    }

    fn mul(self, mut a: u8, mut b: u8) -> u8 {
        let mut value = 0;
        while b != 0 {
            if b & 1 != 0 {
                value ^= a;
            }
            b >>= 1;
            a <<= 1;
            if a & self.size() != 0 {
                a ^= self.modulus;
            }
        }
        value
    }

    fn pow(self, mut a: u8, mut exponent: u8) -> u8 {
        let mut value = 1;
        while exponent != 0 {
            if exponent & 1 != 0 {
                value = self.mul(value, a);
            }
            a = self.mul(a, a);
            exponent >>= 1;
        }
        value
    }

    fn inverse(self, a: u8) -> u8 {
        assert_ne!(a, 0);
        self.pow(a, self.size() - 2)
    }

    fn trace(self, a: u8) -> u8 {
        let mut value = 0;
        let mut power = a;
        for _ in 0..self.degree {
            value ^= power;
            power = self.mul(power, power);
        }
        assert!(value <= 1);
        value
    }

    fn polynomial(self, bits: u8, x: u8) -> u8 {
        let mut value = 0;
        for i in (0..8).rev() {
            value = self.mul(value, x) ^ ((bits >> i) & 1);
        }
        value
    }

    fn verify(self) {
        for a in 0..self.size() {
            assert_eq!(self.pow(a, self.size()), a);
            if a != 0 {
                assert_eq!(self.mul(a, self.inverse(a)), 1);
            }
            let solutions = (0..self.size())
                .filter(|&y| self.mul(y, y) ^ y == a)
                .count();
            assert_eq!(solutions, if self.trace(a) == 0 { 2 } else { 0 });
        }
    }
}

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
struct Count {
    total: i64,
    affine_regular: i64,
    finite_poles: i64,
    infinity: i64,
}

fn count(field: Field, numerator: u8, constant: u8, denominator: u8) -> Count {
    assert!((1..8).contains(&numerator));
    assert!(constant <= 1);
    let mut affine_regular = 0;
    let mut trace_regular = 0;
    let mut finite_poles = 0;
    for x in 0..field.size() {
        let h = field.polynomial(denominator, x);
        let n = field.polynomial(numerator, x);
        if h == 0 {
            // Every root is a genuine simple pole: h is separable and n != 0.
            assert_ne!(n, 0);
            let derivative = if denominator == 0b1011 {
                field.mul(x, x) ^ 1
            } else {
                assert_eq!(denominator, 0b1101);
                field.mul(x, x)
            };
            assert_ne!(derivative, 0);
            finite_poles += 1;
            continue;
        }
        let rhs = x ^ field.mul(n, field.inverse(h)) ^ constant;
        let by_enumeration = (0..field.size())
            .filter(|&y| field.mul(y, y) ^ y == rhs)
            .count() as i64;
        let by_trace = if field.trace(rhs) == 0 { 2 } else { 0 };
        assert_eq!(by_enumeration, by_trace);
        affine_regular += by_enumeration;
        trace_regular += by_trace;
    }
    assert_eq!(affine_regular, trace_regular);
    assert_eq!(finite_poles, if field.degree == 3 { 3 } else { 0 });
    // Infinity is a simple pole since the leading term is x and deg(n)<deg(h).
    // A simple pole in a degree-two Artin-Schreier cover has one point above it.
    let infinity = 1;
    Count {
        total: affine_regular + finite_poles + infinity,
        affine_regular,
        finite_poles,
        infinity,
    }
}

fn translated_numerator(n: u8) -> u8 {
    (n & 0b110) | ((n ^ (n >> 1) ^ (n >> 2)) & 1)
}

fn weil_polynomial(counts: [i64; 3]) -> [i64; 7] {
    let [n1, n2, n3] = counts;
    let [s1, s2, s3] = [3 - n1, 5 - n2, 9 - n3];
    let a1 = -s1;
    let twice_a2 = -(s2 + a1 * s1);
    assert_eq!(twice_a2 % 2, 0);
    let a2 = twice_a2 / 2;
    let thrice_a3 = -(s3 + a1 * s2 + a2 * s1);
    assert_eq!(thrice_a3 % 3, 0);
    let a3 = thrice_a3 / 3;
    [1, a1, a2, a3, 2 * a2, 4 * a1, 8]
}

fn main() {
    let fields = [
        Field { degree: 1, modulus: 0b11 },
        Field { degree: 2, modulus: 0b111 },
        Field { degree: 3, modulus: 0b1011 },
    ];
    for field in fields {
        field.verify();
    }
    // Both binary cubics have no F2 root, hence are irreducible.
    for h in [0b1011, 0b1101] {
        for x in 0..2 {
            assert_ne!(fields[0].polynomial(h, x), 0);
        }
    }
    let target_counts = [1, 5, 4];
    let target_weil = [1, -2, 2, -3, 4, -8, 8];
    assert_eq!(weil_polynomial(target_counts), target_weil);
    let mut product = [0_i64; 7];
    for (i, a) in [1, -1, -1, -2, 4].iter().enumerate() {
        for (j, b) in [1, -1, 2].iter().enumerate() {
            product[i + j] += a * b;
        }
    }
    assert_eq!(product, target_weil);

    println!("model: y^2+y=x+(a2*x^2+a1*x+a0)/(x^3+x+1)+c");
    println!("numerator encoding: bit0=a0 bit1=a1 bit2=a2");
    println!("field_moduli=[x+1,x^2+x+1,x^3+x+1]");
    println!("numerator,c,N1,N2,N3,affine_regular1,affine_regular2,affine_regular3,match");
    let mut survivors = Vec::new();
    let mut translated_controls = 0;
    for numerator in 1..8 {
        let transformed = translated_numerator(numerator);
        assert_ne!(transformed, 0);
        assert_eq!(translated_numerator(transformed), numerator);
        for constant in 0..2 {
            let details = fields.map(|field| count(field, numerator, constant, 0b1011));
            let counts = details.map(|entry| entry.total);
            let translated = fields.map(|field| {
                count(field, transformed, constant ^ 1, 0b1101).total
            });
            assert_eq!(counts, translated);
            translated_controls += 1;
            let matches = counts == target_counts;
            if matches {
                assert_eq!(weil_polynomial(counts), target_weil);
                survivors.push((numerator, constant));
            }
            println!(
                "{},{},{},{},{},{},{},{},{}",
                numerator, constant, counts[0], counts[1], counts[2],
                details[0].affine_regular, details[1].affine_regular,
                details[2].affine_regular, matches
            );
        }
    }
    assert_eq!(translated_controls, 14);
    assert_eq!(survivors, vec![(2, 1)]);
    println!("projective_pole_contributions=[1,1,4]");
    println!("translated_cubic_controls={}", translated_controls);
    println!("target_weil_descending={:?}", target_weil);
    println!("survivors={:?}", survivors);
    println!("status=zeta-compatible candidates only; explicit divisor map remains open");
    println!("PASS: exhaustive 14-model genus-three screen (dimension-two control only)");
}
