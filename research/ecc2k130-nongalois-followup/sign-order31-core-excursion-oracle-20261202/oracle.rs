// Proposal only: not compiled or executed. Tiny division-free controls.
type M = Vec<Vec<u32>>;
type P = Vec<u32>;
type PM = Vec<Vec<P>>;
fn add(a:u32,b:u32,q:u32)->u32{(a+b)%q}
fn sub(a:u32,b:u32,q:u32)->u32{(a+q-b)%q}
fn mul(a:u32,b:u32,q:u32)->u32{a*b%q}
fn v(a:u32,k:u32)->u32{a.trailing_zeros().min(k)}
fn one(l:usize)->P{let mut p=vec![0;l];p[0]=1;p}
fn pmul(a:&P,b:&P,q:u32)->P{
    let mut p=vec![0;a.len()];
    for (i,&x) in a.iter().enumerate(){
        if x!=0{for (j,&y) in b.iter().take(a.len()-i).enumerate(){p[i+j]=add(p[i+j],mul(x,y,q),q);}}
    }p
}
fn det(a:&PM,l:usize,q:u32)->P{
    fn walk(a:&PM,i:usize,used:usize,neg:bool,t:&P,out:&mut P,q:u32){
        if i==a.len(){for (x,&y) in out.iter_mut().zip(t){*x=if neg{sub(*x,y,q)}else{add(*x,y,q)};}return;}
        for j in 0..a.len(){if used&(1<<j)==0{
            let z=pmul(t,&a[i][j],q);
            if z.iter().any(|&x|x!=0){walk(a,i+1,used|(1<<j),neg^((used>>(j+1)).count_ones()%2!=0),&z,out,q);}
        }}
    }
    let mut p=vec![0;l];walk(a,0,0,false,&one(l),&mut p,q);p
}
fn linear(a:&M,l:usize,q:u32)->PM{
    (0..a.len()).map(|i|(0..a.len()).map(|j|{
        let mut p=vec![0;l];p[0]=if i==j{1}else{0};p[1]=sub(0,a[i][j],q);p
    }).collect()).collect()
}
fn ids(s:&[u32],c:bool)->Vec<usize>{(0..s.len()).filter(|&i|(s[i]==0)==c).collect()}
fn block(a:&M,ix:&[usize])->M{ix.iter().map(|&i|ix.iter().map(|&j|a[i][j]).collect()).collect()}
// Path-only cap, not total graph admission. None = censored or overflow.
fn counts(a:&M,s:&[u32],k:u32,cap:u64)->Option<(u64,u64)>{
    let c=ids(s,true);let n=ids(s,false);
    let mut b=vec![[0u64;3];a.len()];let mut d=b.clone();
    for &i in &n{for &x in &c{
        let u=v(a[x][i],k);let w=v(a[i][x],k);
        if u<k{b[i][u as usize]+=1;}if w<k{d[i][w as usize]+=1;}
    }}
    let mut w1=0u64;let mut w2=0u64;
    for &i in &n{for u in 0..k{for w in 0..k-u{
        w1=w1.checked_add(b[i][u as usize].checked_mul(d[i][w as usize])?)?;
        if w1>cap{return None;}
    }}}
    if k==3{for &i in &n{for &j in &n{
        let t=v(a[i][j],k);
        for u in 0..k-t{for w in 0..k-t-u{
            w2=w2.checked_add(b[i][u as usize].checked_mul(d[j][w as usize])?)?;
            if w2>cap-w1{return None;}
        }}
    }}}
    Some((w1,w2))
}
fn traces(a:&M,q:u32)->Vec<u32>{
    let n=a.len();
    let mut x:M=(0..n).map(|i|(0..n).map(|j|if i==j{1}else{0}).collect()).collect();
    let mut out=Vec::new();
    for _ in 0..8{
        x=(0..n).map(|i|(0..n).map(|j|(0..n).fold(0,|t,h|add(t,mul(x[i][h],a[h][j],q),q))).collect()).collect();
        out.push((0..n).fold(0,|t,i|add(t,x[i][i],q)));
    }out
}
fn verify(a:&M,s:&[u32],k:u32){
    let q=1<<k;let l=3*a.len()+4;assert!(a.len()<=5);
    for i in 0..a.len(){for j in 0..a.len(){
        assert!(a[i][j]<q);
        if a[i][j]!=0{assert!(v(a[i][j],k) as i32 >= (if s[j]>0{1}else{0})+s[i] as i32-s[j] as i32);}
    }}
    let c=ids(s,true);let n=ids(s,false);
    let mut schur=linear(&block(a,&c),l,q);
    let mut w1=0u64;let mut w2=0u64;
    for (i,&x) in c.iter().enumerate(){for (j,&y) in c.iter().enumerate(){
        let mut e1=0;let mut e2=0;
        for &u in &n{
            let z=mul(a[x][u],a[u][y],q);
            if z!=0{w1+=1;}e1=add(e1,z,q);
            for &v in &n{
                let z=mul(mul(a[x][u],a[u][v],q),a[v][y],q);
                if k==3&&z!=0{w2+=1;}if k==2{assert_eq!(z,0);}
                e2=add(e2,z,q);
                for &w in &n{assert_eq!(mul(mul(mul(a[x][u],a[u][v],q),a[v][w],q),a[w][y],q),0);}
            }
        }
        assert_eq!(e1%2,0);assert_eq!(e2%4,0);
        schur[i][j][2]=sub(0,e1,q);if k==3{schur[i][j][3]=sub(0,e2,q);}
    }}
    let mut corr=one(l);let mut prefix=0;
    for (i,&x) in n.iter().enumerate(){
        corr[1]=sub(corr[1],a[x][x],q);
        if k==3{
            corr[2]=add(corr[2],mul(prefix,a[x][x],q),q);
            for &y in &n[..i]{corr[2]=sub(corr[2],mul(a[x][y],a[y][x],q),q);}
        }prefix=add(prefix,a[x][x],q);
    }
    assert_eq!(corr,det(&linear(&block(a,&n),l,q),l,q));
    let d=pmul(&corr,&det(&schur,l,q),q);
    assert_eq!(d,det(&linear(a,l,q),l,q));
    let mut t=[0;9];
    for m in 1..=8{
        let mut z=mul(m as u32%q,d.get(m).copied().unwrap_or(0),q);
        for i in 1..m{z=add(z,mul(d.get(i).copied().unwrap_or(0),t[m-i],q),q);}
        t[m]=sub(0,z,q);
    }
    assert_eq!(t[1..],traces(a,q)[..]);
    assert_eq!(counts(a,s,k,w1+w2),Some((w1,w2)));
    if w1+w2>0{assert_eq!(counts(a,s,k,w1+w2-1),None);}
}
#[test]
fn hand_controls(){
    for k in [2,3]{
        verify(&vec![vec![1,1],vec![2,2]],&[0,1],k);
        verify(&vec![vec![2,0],vec![0,2]],&[1,1],k);
        verify(&vec![vec![2,2],vec![2,2]],&[1,1],k);
        verify(&vec![vec![1,1],vec![1,1]],&[0,0],k);
        verify(&vec![],&[],k);
    }
}
#[test]
fn two_state(){
    for k in [2,3]{let q=1<<k;
        for a in 0..q{for b in 0..q{for c in (0..q).step_by(2){for d in (0..q).step_by(2){
            verify(&vec![vec![a,b],vec![c,d]],&[0,1],k);
        }}}}
    }
}
#[test]
fn fixed_carry(){
    let mut cases=0;
    for k in [2u32,3]{
        let q=1<<k;let step=1u32<<(k-1);
        let choices:Vec<Vec<u32>>=(0..5u32).map(|e|(0..q).filter(|&a|a==0||e%(1<<((k-1).saturating_sub(v(a,k))))==0).collect()).collect();
        let total:usize=choices.iter().map(Vec::len).product();
        for id in 0..total{
            let mut x=id;let mut p=[0;5];
            for i in 0..5{p[i]=choices[i][x%choices[i].len()];x/=choices[i].len();}
            for off in [0,2*step]{
                let a:M=(0..5).map(|i|(0..5).map(|j|{
                    let e=2*j as i32-i as i32;
                    if (0..5).contains(&e){p[e as usize]}else{0}
                }).collect()).collect();
                let s:Vec<u32>=(0..5).map(|i|(k-1).saturating_sub((i+off).trailing_zeros())).collect();
                verify(&a,&s,k);cases+=1;
            }
        }
    }assert_eq!(cases,2560);
}
