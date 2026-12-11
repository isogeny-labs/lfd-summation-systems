// Actual Abel coframe controls; old adapter source stays byte-for-byte frozen.
// Deterministic, no target dispatch; F4 support and F8 coefficients distinct.
include!("2026-12-11-jacobian-normalized-second-jet.rs");

fn fm(mut a:u8,mut b:u8,poly:u8)->u8 {
    let top=if poly==7 {4} else {8};
    let mut c=0;
    while b!=0 {if b&1!=0 {c^=a;} b>>=1;a<<=1;if a&top!=0 {a^=poly;}}
    c
}
fn fi(a:u8,poly:u8)->u8 {
    assert_ne!(a,0);
    let mut b=1;
    for _ in 0..(if poly==7 {2} else {6}) {b=fm(b,a,poly);}
    assert_eq!(fm(a,b,poly),1);b
}
fn fd(a:V,b:V,poly:u8)->u8 {(0..3).fold(0,|z,i|z^fm(a[i],b[i],poly))}
fn from_cols(c:[V;3])->M {std::array::from_fn(|i|std::array::from_fn(|j|c[j][i]))}
fn inverse(m:M,poly:u8)->M {
    let mut a=[[0u8;6];3];
    for i in 0..3 {a[i][..3].copy_from_slice(&m[i]);a[i][3+i]=1;}
    for i in 0..3 {
        let j=(i..3).find(|&j|a[j][i]!=0).expect("non-etale coframe");
        a.swap(i,j);
        let d=fi(a[i][i],poly);
        for v in &mut a[i] {*v=fm(*v,d,poly);}
        let pivot=a[i];
        for (j,row) in a.iter_mut().enumerate() {if j!=i {
            let d=row[i];for k in 0..6 {row[k]^=fm(d,pivot[k],poly);}
        }}
    }
    std::array::from_fn(|i|std::array::from_fn(|j|a[i][j+3]))
}
// f=w. D_i D_j f from derivative of inverse of the pulled-back coframe.
// dm[s] is partial_s M, supplied by the actual Abel chart.
fn abel_jet(m:M,dm:[M;3],poly:u8)->(V,M) {
    let n=inverse(m,poly);let a=n[2];
    let h=std::array::from_fn(|i|std::array::from_fn(|j|{
        let nj=[n[0][j],n[1][j],n[2][j]];
        (0..3).fold(0,|z,s|z^fm(n[s][i],fd(a,dm[s].map(|row|fd(row,nj,poly)),poly),poly))
    }));
    assert_eq!(h,from_cols(h));(a,h)
}
fn mixed(h:M)->V {[h[0][1],h[0][2],h[1][2]]}
fn column_derivative(j:usize,v:V)->M {
    std::array::from_fn(|i|std::array::from_fn(|k|if k==j {v[i]} else {0}))
}
fn check_actual(a:V,h:M,p:M,t:[V;2],b:B,k:usize) {
    assert_eq!(h,ambient(a,p,mixed(h)));
    let got=restrict(a,p,mixed(h),t);
    assert_eq!(got,b);assert_eq!(rank(got),k);
}
#[test] fn actual_abel_coframe_replay() {
    let r=2;let r2=mul(r,r);
    // Secant Q+R, Q=(0,0,1), R=(r,r,1), S=(1,0,0).
    let (a,h)=abel_jet(from_cols([[0,0,1],[r,r,1],[1,0,0]]),[
        column_derivative(0,[0,1,0]),
        column_derivative(1,[r2,1,r2]),
        column_derivative(2,[0,0,1])],13);
    assert_eq!(a,[1,1,0]);assert_eq!(mixed(h),[0,0,inv(r)]);
    check_actual(a,h,CYCLE,[[0,0,1],[r,r,1]],[[1,0],[0,r2^1]],2);
    assert_eq!(gauge(a,mixed(h),[0,0,inv(r)]),[0,inv(r),0]);

    // Doubled flex: symmetric coordinates u=t1*t2, v=t1+t2; not ordered.
    let (a,h)=abel_jet(ID,[
        [[0,0,0],[0,0,0],[1,0,0]],
        [[0,1,0],[0,0,0],[0,0,0]],
        [[0,0,0],[0,0,1],[0,0,0]]],13);
    assert_eq!(a,[0,0,1]);assert_eq!(mixed(h),[0;3]);
    check_actual(a,h,CYCLE,[[1,0,0],[0,1,0]],[[1,0],[0,0]],1);

    // Bitangent support U,V genuinely over F4; compute adjunction
    // coframe and its derivative in y=1 using z'=F_x/F_z.
    let s=2;assert_eq!(fm(s,s,7)^s^1,0);
    let point=|x:u8,z:u8| {
        let z2=fm(z,z,7);let fz=1^fm(x,z2,7);
        let fx=fm(x,x,7)^fm(z,z2,7);
        let d=fi(fz,7);let zp=fm(fx,d,7);
        let v=[x,1,z];let vp=[1,0,zp];
        let col=v.map(|b|fm(b,d,7));
        let der=std::array::from_fn(|i|fm(vp[i],d,7)^fm(v[i],fm(z2,fm(d,d,7),7),7));
        (col,der)
    };
    let (u,du)=point(s,s^1);let (v,dv)=point(s^1,s);
    let (a,h)=abel_jet(from_cols([u,v,[0,0,1]]),[
        column_derivative(0,du),column_derivative(1,dv),column_derivative(2,[0,1,0])],7);
    assert_eq!(a,[1,1,1]);assert_eq!(h,[[1;3];3]);
    // All jet coefficients lie in F2; inclusion into the frozen F8 adapter valid.
    check_actual(a,h,CYCLE,[[1,1,0],[0,1,1]],[[0;2];2],0);
    assert_eq!(gauge(a,mixed(h),[0,1,0]),[0,1,0]);
    // Matched product local equation in first factor; ordinary square identity.
    check_actual([1,0,0],[[1,0,0],[0,0,0],[0,0,0]],ID,[[0,1,0],[0,0,1]],[[0;2];2],0);
}
