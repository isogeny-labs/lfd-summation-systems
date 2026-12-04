// Deterministic GF(16) controls for the E8 quotient chart; not a theta rank test.
// rustc +1.85.1 --edition=2021 -D warnings -C overflow-checks=yes -C opt-level=2
type F = u8;
fn mul(mut a: F, mut b: F) -> F {
    let mut c = 0;
    for _ in 0..4 {
        if b & 1 != 0 { c ^= a; }
        b >>= 1;
        a <<= 1;
        if a & 16 != 0 { a ^= 0x13; }
    }
    c
}
fn sq(a: F) -> F { mul(a,a) }
fn inv(a: F) -> F {
    assert_ne!(a,0);
    let a2=sq(a); let a4=sq(a2); let a8=sq(a4);
    mul(mul(a2,a4),a8)
}
fn div(a:F,b:F)->F { mul(a,inv(b)) }
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
struct J { v:F, d:F }
impl J {
    fn c(v:F)->Self { Self{v,d:0} }
    fn add(self,b:Self)->Self { Self{v:self.v^b.v,d:self.d^b.d} }
    fn mul(self,b:Self)->Self { Self{v:mul(self.v,b.v),d:mul(self.d,b.v)^mul(self.v,b.d)} }
    fn sq(self)->Self { Self::c(sq(self.v)) }
    fn div(self,b:Self)->Self {
        let v=div(self.v,b.v);
        Self{v,d:div(self.d^mul(v,b.d),b.v)}
    }
}
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
struct P { x:F, y:F }
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
struct Chart { x:J, w:J, h:J }
fn chart(p:P,e:F)->Chart {
    let x=sq(p.x);
    let w=div(p.y,p.x)^p.x;
    Chart{x:J{v:x,d:mul(e,x)}, w:J{v:w,d:mul(e,x^inv(x))},h:J::c(1)}
}
fn combine(a:Chart,b:Chart)->Option<Chart> {
    let l=a.x.add(b.x);
    let w=a.w.add(b.w);
    if l.v==0 || w.v==0 { return None; }
    Some(Chart{
        x:a.x.mul(b.x).mul(w.sq()).div(l.sq()),
        w:J::c(1).add(a.x.mul(a.w).add(b.x.mul(b.w)).div(l)).add(l.div(w)),
        h:a.h.mul(b.h).mul(w.div(l)),
    })
}
// Independent chord formula on the original affine curve.
fn chord(p:P,q:P)->P {
    let s=div(p.y^q.y,p.x^q.x);
    let x=sq(s)^s^p.x^q.x^1;
    P{x,y:mul(s^1,x)^p.y^mul(s,p.x)}
}
fn on_curve(p:P)->bool {
    sq(p.y)^mul(p.x,p.y)==mul(sq(p.x),p.x)^sq(p.x)^1
}
// Independent first jet of x-coordinate addition on the Frobenius curve.
// y_F = X(w^2+X), differentiated before applying the ordinary chord.
fn frobenius_chord(a:Chart,b:Chart)->(J,J) {
    let ya=a.x.mul(a.w.sq().add(a.x));
    let yb=b.x.mul(b.w.sq().add(b.x));
    let s=ya.add(yb).div(a.x.add(b.x));
    let x=s.sq().add(s).add(a.x).add(b.x).add(J::c(1));
    let y=s.add(J::c(1)).mul(x).add(ya).add(s.mul(a.x));
    (x,y)
}
fn as_jet(a:Chart) {
    assert_ne!(a.x.v,0);
    assert_eq!(sq(a.w.v)^a.w.v,a.x.v^1^inv(a.x.v));
    assert_eq!(a.w.d,mul(div(a.x.d,a.x.v),a.x.v^inv(a.x.v)));
}
fn main() {
    for a in 1..16 { assert_eq!(mul(a,inv(a)),1); }
    let points:Vec<P>=(1..16).flat_map(|x|(0..16).map(move |y|P{x,y}))
        .filter(|p|on_curve(*p)).collect();
    assert_eq!(points.len(),14);
    let (mut regular,mut equal_x,mut zero_w,mut jets,mut mutation)=(0,0,0,0,0);
    for &p in &points { for &q in &points {
        let a=chart(p,0); let b=chart(q,0);
        if a.x.v==b.x.v {
            equal_x+=1; assert!(combine(a,b).is_none()); continue;
        }
        let r=chord(p,q); assert!(on_curve(r));
        if a.w.v==b.w.v {
            zero_w+=1; assert_eq!(r.x,0); assert!(combine(a,b).is_none()); continue;
        }
        regular+=1;
        assert_ne!(r.x,0);
        for (e,f) in [(0,0),(1,0),(0,1),(1,1)] {
            let a=chart(p,e); let b=chart(q,f);
            let c=combine(a,b).expect("regular pair");
            assert_eq!(c,combine(b,a).unwrap());
            assert_eq!(c.x.v,sq(r.x));
            assert_eq!(c.w.v,div(r.y,r.x)^r.x);
            assert_eq!(c.h.v,div(r.x,mul(p.x,q.x)));
            let (xr,yr)=frobenius_chord(a,b);
            assert_eq!(c.x,xr);
            assert_eq!(sq(c.w.v),div(yr.v,xr.v)^xr.v);
            as_jet(c);
            assert_eq!(div(c.x.d,c.x.v),e^f);
            // Mutant: drop the W term in dlog H. It must differ on some inputs.
            let l=a.x.add(b.x);
            if div(c.h.d,c.h.v)!=div(l.d,l.v) { mutation+=1; }
            jets+=1;
        }
    }}
    assert_eq!(regular+equal_x+zero_w,points.len()*points.len());
    assert!(regular>0 && equal_x>0 && zero_w>0 && mutation>0);
    // Compare genuinely different parenthesizations on identical four-input
    // fixtures. Each direction is a unit vector in the input logarithmic jets.
    // All nonregular groupings are retained in the censor counter.
    let (mut both,mut only_left,mut only_balanced,mut neither,mut four_jets)=(0,0,0,0,0);
    for &p in &points { for &q in &points { for &r in &points { for &s in &points {
        let inputs=[p,q,r,s];
        for i in 0..4 {
            let a=chart(inputs[0],u8::from(i==0));
            let b=chart(inputs[1],u8::from(i==1));
            let c=chart(inputs[2],u8::from(i==2));
            let d=chart(inputs[3],u8::from(i==3));
            let left=combine(a,b).and_then(|ab|combine(ab,c)).and_then(|abc|combine(abc,d));
            let balanced=combine(a,b).and_then(|ab|combine(c,d).and_then(|cd|combine(ab,cd)));
            match (left,balanced) {
                (Some(x),Some(y)) => { assert_eq!(x,y); as_jet(x); assert_eq!(div(x.x.d,x.x.v),1); four_jets+=1; if i==0 { both+=1; } },
                (Some(_),None) => { if i==0 { only_left+=1; } },
                (None,Some(_)) => { if i==0 { only_balanced+=1; } },
                (None,None) => { if i==0 { neither+=1; } },
            }
        }
    }}}}
    assert_eq!(both+only_left+only_balanced+neither,14usize.pow(4));
    assert_eq!(four_jets,4*both);
    assert!(both>0 && neither>0);
    println!("field=GF16 polynomial=0x13 points={} regular_pairs={regular} equal_x={equal_x} zero_w={zero_w} pair_jets={jets} derivative_mutant_differences={mutation}",points.len());
    println!("four_input_both={both} left_only={only_left} balanced_only={only_balanced} neither={neither} four_jets={four_jets}");
    println!("PASS: E8 rational chart addition and first-jet controls; no theta rank or Jacobian verdict");
}
