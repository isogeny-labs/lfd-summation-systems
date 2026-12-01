//! Deterministic exact controls; uncompiled in the originating runtime.
fn mul(mut a:u32, mut b:u32, m:u32, q:u32)->u32 {
    let mut c=0; while b!=0 {if b&1!=0 {c^=a;} b>>=1; a<<=1; if a&q!=0 {a^=m;}} c
}
fn pow(mut a:u32, mut k:u32, m:u32,q:u32)->u32 {
    let mut c=1; while k!=0 {if k&1!=0 {c=mul(c,a,m,q);} k>>=1; a=mul(a,a,m,q);} c
}
fn counts(d:u32,m:u32)->[i64;4] {
    let q=1<<d; let even=(d%2==0) as i64;
    let mut n=[1,1+2*even,2*even,6*even];
    for x in 0..q {for y in 0..q {
        if mul(y,y,m,q)^mul(x,y,m,q)!=pow(x,3,m,q)^1 {continue;}
        n[0]+=1;
        if y==0 {n[1]+=2;n[2]+=1;n[3]+=3;continue;}
        let c=(0..q).filter(|&u|pow(u,3,m,q)^pow(u,2,m,q)==y).count() as i64;
        let f=1^pow(y,q-2,m,q);
        let a=(0..q).filter(|&z|mul(z,z,m,q)^z==f).count() as i64;
        n[1]+=c;n[2]+=a;
        if c==3 {assert_eq!(a,2);n[3]+=6;}
    }} n
}
fn genus4_l(n:[i64;4])->[i64;9] {
    let mut l=[0;9];l[0]=1;
    let mut s=[0;5];for k in 1..=4 {s[k]=(1i64<<k)+1-n[k-1];}
    for k in 1..=4 {
        let a=-(1..=k).map(|i|s[i]*l[k-i]).sum::<i64>();
        assert_eq!(a%(k as i64),0);l[k]=a/(k as i64);
    }
    for k in 0..4 {l[8-k]=(1i64<<(4-k))*l[k];}l
}
fn modpow(mut a:u32,mut k:u32,m:u32)->u32 {
    let mut c=1;while k!=0 {if k&1!=0 {c=c*a%m;}k>>=1;a=a*a%m;}c
}
#[test] fn cubic_point_counts() {
    let want=[[4,3,5,3],[8,11,9,15],[4,9,5,15],[16,31,21,51]];
    for (i,m) in [3,7,11,19].into_iter().enumerate() {
        let got=counts((i+1) as u32,m);assert_eq!(got,want[i]);
        assert_eq!(got[3],got[2]+2*got[1]-2*got[0]);
        println!("{} {:?}",i+1,got);
    }
    let c=genus4_l([3,11,9,31]);let d=genus4_l([5,9,5,21]);
    assert_eq!(c,[1,0,3,0,8,0,12,0,16]);
    assert_eq!(d,[1,2,4,4,5,8,16,16,16]);
    let mod2=|v:&[i64]|->usize{v.iter().rposition(|x|x%2!=0).unwrap()};
    assert_eq!((mod2(&c),mod2(&d)),(2,4));
    // Artin factorization: mod2 Y is D times (C/E)^2.
    assert_eq!(mod2(&d)+2*(mod2(&c)-1),6);
}
#[test] fn frozen_cyclotomic_gate() {
    assert_eq!(modpow(2,130,131),1);
    for (k,v) in [(10,107),(26,53),(65,130)] {assert_eq!(modpow(2,k,131),v);assert_ne!(v,1);}
    for d in 1..=130 {for l in 1..=130 {assert_ne!((d*l)%131,0);}}
    let (mut a,mut b)=(0u32,1u32);
    for _ in 1..131 {(a,b)=(b,(b+2*a)%2);}
    assert_eq!(b,1);
    for r in 1..=130 {
        let gy=1+131*130;let fy=261+129*r;let fd=1+r;
        assert_eq!(fy-fd,260+128*r);
        assert_eq!((gy-131)-(fy-fd),128*(130-r));
    }
    assert_eq!(261+129,390);assert_eq!(260+128,388);
    assert_eq!(128*129,16512);
}
