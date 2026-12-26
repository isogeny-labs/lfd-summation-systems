// Conditional imaginary support grammar only. No target geometry or solver.
use std::collections::BTreeSet;

fn distribute(n: usize, mins: &[usize], prefix: &mut Vec<usize>, emit: &mut impl FnMut(&[usize])) {
    if mins.is_empty() {
        if n == 0 { emit(prefix); }
        return;
    }
    let tail: usize = mins[1..].iter().sum();
    if n < mins[0] + tail { return; }
    for x in mins[0]..=n-tail {
        prefix.push(x);
        distribute(n-x, &mins[1..], prefix, emit);
        prefix.pop();
    }
}
fn direct(b: &[i8]) -> Option<usize> {
    let n = b.len();
    let p = 2*n+1;
    let mut v = vec![0i8;p];
    for (j,&x) in b.iter().enumerate() { v[j+1]=x; v[p-j-1]=-x; }
    let w: Vec<i8> = (0..p).map(|i| 2*v[i]+v[(i+p-1)%p]+v[(i+1)%p]).collect();
    if w.iter().any(|&x| x.abs()>1) { return None; }
    assert_eq!(w[0],0);
    for j in 1..=n { assert_eq!(w[j],-w[p-j]); }
    Some(w[1..=n].iter().filter(|&&x| x!=0).count())
}
fn generate(n: usize, e: usize, target: &[usize]) -> BTreeSet<(Vec<i8>,usize)> {
    let mut out=BTreeSet::new();
    for a in 0..=1usize {
        for t in 1..=e {
            if 2*t-a>e { continue; }
            for mask in 0..(1usize<<(t-1)) {
                let s=mask.count_ones() as usize;
                let ep=4*t-2*a-1-2*s;
                if !target.contains(&ep) {continue;}
                let mut run_min=vec![2;t];
                run_min[t-1]-=a;
                // The first run must have length >=2 unless it also reaches
                // the terminal edge; the t=1,a=1 case is checked directly.
                let mut gaps=vec![0usize;t];
                let mut variable=Vec::new();
                for j in 0..t-1 {
                    if (mask>>j)&1==1 { gaps[j]=1; }
                    else {variable.push(j);}
                }
                if a==0 {variable.push(t-1);}
                let mins: Vec<usize> = variable.iter().map(|&j|if j==t-1 {1}else{2}).collect();
                if n<e+s {continue;}
                distribute(n-e-s,&mins,&mut Vec::new(),&mut |vv|{
                    let mut gg=gaps.clone();
                    for (&j,&x) in variable.iter().zip(vv) {gg[j]=x;}
                    distribute(e,&run_min,&mut Vec::new(),&mut |rr|{
                        for signs in 0..(1usize<<t) {
                            let mut b=Vec::with_capacity(n);
                            let mut ok=true;
                            for j in 0..t {
                                let start=if (signs>>j)&1==0 {1i8}else{-1};
                                if j>0 && gg[j-1]==1 && b[b.len()-2]==start {ok=false;break;}
                                for i in 0..rr[j] {b.push(if i%2==0 {start}else{-start});}
                                b.extend(std::iter::repeat(0).take(gg[j]));
                            }
                            if !ok {continue;}
                            assert_eq!(b.len(),n);
                            assert_ne!(b[0],0);
                            assert_eq!(direct(&b),Some(ep));
                            assert!(out.insert((b,ep)), "duplicate");
                        }
                    });
                });
            }
        }
    }
    out
}
fn moments(b: &[i8],p:i64)->[i64;4] {
    let mut m=[0;4];
    for (i,&x) in b.iter().enumerate() {
        let r=(i+1) as i64;
        let r2=r*r%p;
        let mut u=r;
        for v in &mut m {
            *v=(*v+(x as i64)*u).rem_euclid(p);
            u=u*r2%p;
        }
    }
    m
}
#[test]
fn grammar_small_exhaustive() {
    // Compare generation to direct convolution, including negatives,
    // no moments assumed. n=2..6 covers terminal joins and singleton gaps.
    for n in 2..=6usize {
        let targets:Vec<usize>=(0..=n).collect();
        let mut by_e=vec![BTreeSet::new();n+1];
        for mut code in 0..3usize.pow(n as u32) {
            let mut b=Vec::new();
            for _ in 0..n {b.push((code%3) as i8-1);code/=3;}
            if b[0]==0 {continue;}
            let e=b.iter().filter(|&&x|x!=0).count();
            if let Some(ep)=direct(&b) {by_e[e].insert((b,ep));}
        }
        for e in 1..=n {assert_eq!(generate(n,e,&targets),by_e[e],"n={n} e={e}");}
    }
}
#[test]
fn grammar_target() {
    for (e,expected) in [(7,[950,3972]),(9,[1436,10728])] {
        let rows=generate(65,e,&[7,9]);
        let mut counts=[[0usize;5];2];
        for (b,ep) in rows {
            let i=if ep==7 {0}else{1};
            counts[i][0]+=1;
            let m=moments(&b,131);
            if m[0]!=0 {continue;} counts[i][1]+=1;
            if m[1]!=0 {continue;} counts[i][2]+=1;
            if m[2]!=0 {continue;} counts[i][3]+=1;
            if m[3]==0 {continue;} counts[i][4]+=1;
            let support:Vec<_>=b.iter().enumerate().filter(|(_,x)|**x!=0).map(|(j,x)|(j as i32+1)*(*x as i32)).collect();
            println!("SURVIVOR e={e} ep={ep} support={support:?} moments={m:?}");
        }
        for i in 0..2 {
            assert_eq!(counts[i][0],expected[i]);
            println!("GRAMMAR e={e} ep={} counts={:?}",[7,9][i],counts[i]);
        }
    }
}
