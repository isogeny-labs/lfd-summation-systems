// Additional deterministic symmetric control. Inherits the frozen nonsymmetric control unchanged.
// Rust 1.85.1, no randomness, no target inputs.
include!("2026-12-17-jacobian-degree-three-graph-replay.rs");

#[test]
fn symmetric_character_and_inversion(){
    let (t,s,l)=setup(); let ps=points();
    assert_eq!(l,[[1,0,13],[175,1,92],[174,1,92]]);
    // Inversion on projective line coefficients: (a,b,c) -> (a+b,b,c).
    let inv=|[a,b,c]:[F;3]|[a^b,b,c];
    assert_eq!(inv(l[0]),l[0]);assert_eq!(inv(l[1]),l[2]);assert_eq!(inv(l[2]),l[1]);
    let mut eig=[1;3];let mut count=0;
    for i in 1..3 {
        let mut e=None;
        for &p in &ps {
            let q=add(p,t);
            let (a,b,c,d)=(f(l[i],p),f(l[0],p),f(l[i],q),f(l[0],q));
            if a==0||b==0||c==0||d==0 {continue;}
            let x=div(mul(c,b),mul(d,a));if let Some(old)=e {assert_eq!(x,old);}else{e=Some(x);}
            count+=1;
        }
        eig[i]=e.unwrap();
    }
    assert_eq!(eig,[1,189,188]);assert_eq!(mul(eig[1],eig[2]),1);
    assert_ne!(eig[1],eig[2]);assert_ne!(eig[1],1);assert_ne!(eig[2],1);
    // Independence follows already from distinct eigenvalues and nonzero lines.
    // s01+s02 is inversion-fixed but has distinct nonzero character components.
    for &p in &ps {
        assert_eq!(f(l[0],neg(p)),f(l[0],p));
        assert_eq!(f(l[1],neg(p)),f(l[2],p));
        assert_eq!(f(l[2],neg(p)),f(l[1],p));
    }
    // An explicit nonzero witness for each graph numerator.
    assert_ne!(num(l,0,1,None,s),0);assert_ne!(num(l,0,2,None,neg(s)),0);
    assert_ne!(num(l,1,2,s,neg(s)),0);
    println!("symmetric character factors={eig:?} ratio_checks={count} inversion_point_checks={}",3*ps.len());
}
fn symmetric_ratio(l:[[F;3];3],c:F)->J{
    let t=[0,c,0,0];let w=times(times(t,t),t);
    let mut ff=[[0;4];2];for (i,line) in [l[2],l[1]].iter().enumerate(){
        for k in 0..4 {ff[i][k]=mul(line[0],t[k])^mul(line[2],w[k]);}
        ff[i][0]^=line[1];
    }
    unit_div(ff[0],ff[1])
}
#[test]
fn symmetric_boundary_and_off_diagonal(){
    let (t,s,l)=setup();let a=l[1][0];let b=sq(a);
    assert_eq!((a,b),(0xaf,0xa3));
    let rs:Vec<J>=(0..=255u8).map(|c|symmetric_ratio(l,c)).collect();
    let(mut tested,mut censored)=(0,0);
    for c in 0..=255u8 {for d in 0..=255u8 {
        let r=rs[c as usize];let q=rs[d as usize];
        let n=[r[0]^q[0],r[1]^q[1],r[2]^q[2],r[3]^q[3]];
        assert_eq!(n[0],0);
        if c==d {assert_eq!(n,[0;4]);censored+=1;continue;}
        let h=[div(n[1],c^d),div(n[2],c^d),div(n[3],c^d)];
        assert_eq!(h,[1,mul(a,c^d),mul(b,sq(c)^mul(c,d)^sq(d))]);tested+=1;
    }}
    assert_eq!((tested,censored),(65280,256));
    let q=add(s,t); assert_ne!(s,q); assert_eq!(num(l,1,2,s,q),0);
    assert_ne!(f(l[2],s),0);assert_ne!(f(l[2],q),0);
    // x-x(S) is a local parameter because F_y=x!=0; differentiate f1/f2.
    let(x,y)=s.unwrap();assert_ne!(x,0);
    let slope=div(l[1][0]^div(sq(x)^y,x),f(l[2],s));assert_ne!(slope,0);
    assert_ne!(s,neg(s));assert_ne!(num(l,1,2,s,neg(s)),0);
    println!("symmetric a={a:02x} quadratic={b:02x} transverse={tested} censored={censored} slope={slope:02x}");
}
