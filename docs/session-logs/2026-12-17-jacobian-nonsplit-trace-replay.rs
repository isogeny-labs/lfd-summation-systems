// Frozen det-three control, genuinely nonsplit over F16. No target inputs or RNG.
// Base byte model and previously executed symmetric control are unchanged.
include!("2026-12-17-jacobian-symmetric-graph-replay.rs");
type Q=[F;2]; // a+bY, Y^2=alpha Y + alpha^3+1
const AL:F=13;
const B:F=92;
fn bq(a:F)->Q{[a,0]}
fn aq(a:Q,b:Q)->Q{[a[0]^b[0],a[1]^b[1]]}
fn mq(a:Q,b:Q)->Q{
    let d=mul(a[1],b[1]);
    [mul(a[0],b[0])^mul(d,mul(sq(AL),AL)^1),
     mul(a[0],b[1])^mul(a[1],b[0])^mul(d,AL)]
}
fn cq(a:Q)->Q{[a[0]^mul(a[1],AL),a[1]]}
fn dq(a:Q,b:Q)->Q{
    let c=cq(b);let n=mq(b,c);assert_eq!(n[1],0);assert_ne!(n[0],0);
    let t=mq(a,c);[div(t[0],n[0]),div(t[1],n[0])]
}
fn tq(a:Q)->F{mul(a[1],AL)}
fn evalq(a:Q,y:F)->F{a[0]^mul(a[1],y)}
type QPt=Option<(Q,Q)>;
fn translate(p:Pt)->QPt{
    let x=bq(AL);let y=[0,1];
    let (u,v)=match p{None=>return Some((x,y)),Some(t)=>t};
    assert_ne!(u,AL);
    let l=dq(aq(bq(v),y),bq(u^AL));
    let xx=aq(aq(mq(l,l),l),bq(u^AL));
    let yy=aq(aq(mq(l,aq(bq(u),xx)),xx),bq(v));
    assert_eq!(aq(mq(yy,yy),mq(xx,yy)),aq(mq(mq(xx,xx),xx),bq(1)));
    Some((xx,yy))
}
fn basep(p:Pt)->QPt{p.map(|(x,y)|(bq(x),bq(y)))}
fn evalp(p:QPt,y:F)->Pt{p.map(|(u,v)|(evalq(u,y),evalq(v,y)))}
// Ratio h=(N01+N02)/N12. Both numerator and denominator descend to F16.
// Homogeneous evaluation at O is (X:Y:Z)=(0:1:0).
fn hom(p:QPt)->(Q,Q,Q){match p{None=>(bq(0),bq(1),bq(0)),Some((x,y))=>(x,y,bq(1))}}
fn hq(p:QPt,q:QPt)->Option<Q>{
    let(x,y,z)=hom(p);let(u,v,w)=hom(q);
    let d=aq(aq(mq(x,v),mq(u,y)),mq(bq(B),aq(mq(x,w),mq(u,z))));
    let n=mq(bq(AL),aq(mq(z,u),mq(w,x)));
    if d==[0,0]{None}else{Some(dq(n,d))}
}
#[test]
fn nonsplit_trace_actual_control(){
    let(t,s,l)=setup();let(xt,yt)=t.unwrap();
    assert_eq!(xt,AL);assert_eq!(l[1][2],B);
    let base:Vec<F>=(0..=255u8).filter(|&x|pow(x,16)==x).collect();
    assert_eq!(base.len(),16);assert!(base.contains(&AL)&&base.contains(&B));
    assert_eq!(pow(yt,16),yt^AL);assert_ne!(pow(yt,16),yt);
    assert_eq!(pow(l[1][0],16),l[2][0]);
    assert_eq!(pow(l[2][0],16),l[1][0]);
    assert!(base.iter().all(|&y|!on(Some((AL,y)))));
    // The actual universal point has [2]P=-P, not just a root of a chosen equation.
    let x=bq(AL);let y=[0,1];let slope=aq(x,dq(y,x));
    let xx=aq(mq(slope,slope),slope);
    let yy=aq(aq(mq(slope,aq(x,xx)),xx),y);
    assert_eq!((xx,yy),(x,aq(x,y)));
    // Kernel line identity: the other valid line has a different x polynomial.
    assert_ne!(s.unwrap().0,AL);
    let ps:Vec<Pt>=points().into_iter().filter(|p|match p{None=>true,Some((x,y))=>base.contains(x)&&base.contains(y)}).collect();
    assert_eq!(ps.len(),16);
    let(mut checked,mut censored,mut nonzero)=(0,0,0);
    for &p in &ps {for &q in &ps {
        let a=hq(basep(p),basep(q));
        let tp=translate(p);let tq0=translate(q);
        assert_eq!(evalp(tp,yt),add(p,t));assert_eq!(evalp(tp,yt^AL),add(p,neg(t)));
        let b=hq(tp,tq0);
        match(a,b){
            (Some(a),Some(b))=>{
                assert_eq!(a[1],0);assert_eq!(tq(b),a[0]);
                // This is an independent check using split point evaluations, not the trace algorithm.
                let split=|p,q|div(num(l,0,1,p,q)^num(l,0,2,p,q),num(l,1,2,p,q));
                assert_eq!(a[0],split(p,q));
                assert_eq!(evalq(b,yt),split(add(p,t),add(q,t)));
                assert_eq!(evalq(b,yt^AL),split(add(p,neg(t)),add(q,neg(t))));
                assert_eq!(a[0]^tq(b),0); // wrong-character sum is killed
                assert_eq!(1^tq(bq(1)),1); // canonical seed survives, trace(1)=0
                if a[0]!=0{nonzero+=1;assert_ne!(b[1],0);}
                checked+=1;
            }
            _=>{censored+=1;} // ratio chart may be undefined; never classify as zero
        }
    }}
    assert_eq!(checked+censored,256);
    assert!(checked>0&&nonzero>0&&censored>0);
    let p=Some((0,1));let q=Some((1,0));
    assert_eq!(hq(basep(p),basep(q)),Some(bq(div(AL,B^1))));
    let b=hq(translate(p),translate(q)).unwrap();
    assert_ne!(tq(b),0);assert_eq!(tq(b),div(AL,B^1));
    println!("nonsplit base=F16 checked={checked} censored={censored} nonzero_pair_trace={nonzero}");
}
