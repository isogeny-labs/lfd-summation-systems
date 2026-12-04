// Deterministic qualification of bounded PLU lift, not a Jacobian test.
type Bit = Vec<Vec<u8>>;
type R = (i64,i64);
type Mat = Vec<Vec<R>>;
fn eye(n:usize)->Bit {(0..n).map(|i|(0..n).map(|j|u8::from(i==j)).collect()).collect()}
fn bmul(a:&Bit,b:&Bit)->Bit {
 let n=a.len(); let mut c=vec![vec![0;n];n];
 for i in 0..n { for k in 0..n { if a[i][k]!=0 { for j in 0..n {c[i][j]^=b[k][j];}}}} c
}
fn perm(p:&[usize])->Bit {let n=p.len();let mut m=vec![vec![0;n];n];for i in 0..n {m[i][p[i]]=1;}m}
fn plu(c:&Bit)->Option<(Vec<usize>,Bit,Bit)>{
 let n=c.len();let mut q:Vec<usize>=(0..n).collect();let mut l=eye(n);let mut v=c.clone();
 for k in 0..n {
  let p=(k..n).find(|&i|v[i][k]==1)?;
  q.swap(k,p);v.swap(k,p);
  for j in 0..k {let t=l[k][j];l[k][j]=l[p][j];l[p][j]=t;}
  for i in k+1..n {if v[i][k]==1 {l[i][k]=1;for j in k..n {let x=v[k][j];v[i][j]^=x;}}}
 }
 Some((q,l,v))
}
fn reflections(q:&[usize])->(Vec<usize>,Vec<usize>){
 let n=q.len();let mut p=vec![0;n];for i in 0..n {p[q[i]]=i;}
 let mut s=vec![0;n];let mut t=vec![0;n];let mut seen=vec![false;n];
 for i in 0..n {if seen[i]{continue;}let mut cyc=vec![];let mut j=i;while !seen[j]{seen[j]=true;cyc.push(j);j=p[j];}
  assert_eq!(j,i);let m=cyc.len();for k in 0..m {s[cyc[k]]=cyc[(m-k)%m];t[cyc[k]]=cyc[(1+m-k)%m];}
 }
 for i in 0..n {assert_eq!(s[s[i]],i);assert_eq!(t[t[i]],i);assert_eq!(t[s[i]],p[i]);}
 (s,t)
}
fn add(x:R,y:R)->R{(x.0+y.0,x.1+y.1)}
fn mul(x:R,y:R)->R{(x.0*y.0-2*x.1*y.1,x.0*y.1+x.1*y.0-x.1*y.1)}
fn weight(x:R)->i64{x.0.abs()+2*x.1.abs()}
fn rmul(a:&Mat,b:&Mat)->Mat{
 let n=a.len();let mut c=vec![vec![(0,0);n];n];for i in 0..n {for k in 0..n {if a[i][k]!=(0,0){for j in 0..n {c[i][j]=add(c[i][j],mul(a[i][k],b[k][j]));}}}}c
}
fn crt(a:&Mat,e:i64)->Bit{a.iter().map(|r|r.iter().map(|&(x,y)|(x+e*y).rem_euclid(2) as u8).collect()).collect()}
fn triangular(a:&Bit)->Mat{a.iter().enumerate().map(|(i,r)|r.iter().enumerate().map(|(j,&x)|if i==j{assert_eq!(x,1);(1,0)}else{(0,i64::from(x))}).collect()).collect()}
fn involution(s:&[usize])->Mat{
 let n=s.len();let mut m=vec![vec![(0,0);n];n];
 for i in 0..n {let j=s[i];if i==j{m[i][i]=(1,0);}else if i<j{assert_eq!(s[j],i);m[i][i]=(-1,-1);m[j][j]=(-1,-1);m[i][j]=(2,1);m[j][i]=(0,1);
 let d=add(mul(m[i][i],m[j][j]),mul((-1,0),mul(m[i][j],m[j][i])));assert_eq!(d,(1,0));}}
 assert_eq!(crt(&m,0),eye(n));assert_eq!(crt(&m,1),perm(s));m
}
fn dump(label:&str,a:&Bit){println!("{label}");for row in a{println!("{}",row.iter().map(|&x|char::from(b'0'+x)).collect::<String>());}}
fn verify(c:&Bit,emit:bool)->bool{
 let n=c.len();let Some((q,l,v))=plu(c) else{return false;};
 for i in 0..n {assert_eq!(l[i][i],1);assert_eq!(v[i][i],1);for j in 0..n {if i<j{assert_eq!(l[i][j],0);}if i>j{assert_eq!(v[i][j],0);}}}
 assert_eq!(bmul(&perm(&q),c),bmul(&l,&v));let(s,t)=reflections(&q);
 let sl=involution(&s);let tl=involution(&t);let ll=triangular(&l);let vl=triangular(&v);
 let u=rmul(&rmul(&sl,&tl),&rmul(&ll,&vl));
 assert_eq!(crt(&u,0),eye(n));assert_eq!(&crt(&u,1),c);
 let max=u.iter().flatten().map(|&x|weight(x)).max().unwrap();
 assert!(max<=196*n as i64);
 let direct:Mat=c.iter().enumerate().map(|(i,r)|r.iter().enumerate().map(|(j,&x)|if i==j{(-1,i64::from(x)-1)}else{(0,i64::from(x))}).collect()).collect();
 assert_eq!(crt(&direct,0),eye(n));assert_eq!(&crt(&direct,1),c);
 if emit {
  let mut mutation=l.clone();mutation[1][0]^=1;assert_ne!(bmul(&mutation,&v),bmul(&perm(&q),c));
  let mut singular=c.clone();singular[0]=singular[1].clone();assert!(plu(&singular).is_none());
  println!("Q row map={q:?}\nS row map={s:?}\nT row map={t:?}");
  dump("L",&l);dump("V",&v);
  println!("U pairs (a,b)");for row in &u{println!("{}",row.iter().map(|&(a,b)|format!("{a},{b}")).collect::<Vec<_>>().join(" "));}
  println!("max_weight_U={max} max_weight_direct={}",direct.iter().flatten().map(|&x|weight(x)).max().unwrap());
 }
 true
}
fn read_matrix(lines:&mut std::str::Lines<'_>,name:&str,n:usize)->Bit{
 assert_eq!(lines.next(),Some(name));(0..n).map(|_|{let s=lines.next().unwrap();assert_eq!(s.len(),n);s.bytes().map(|b|{assert!(b==b'0'||b==b'1');b-b'0'}).collect()}).collect()
}
fn main(){
 let args:Vec<String>=std::env::args().collect();assert_eq!(args.len(),2);
 let mut good=0;for mask in 0..512u32{let c:Bit=(0..3).map(|i|(0..3).map(|j|((mask>>(3*i+j))&1) as u8).collect()).collect();let expected=(1..8u8).all(|x| (0..3).any(|i| (0..3).fold(0u8,|a,j|a^(c[i][j]*((x>>j)&1)))!=0));assert_eq!(verify(&c,false),expected);good+=u32::from(expected);}
 assert_eq!(good,168);println!("exhaustive GL3: {good} invertible, {} singular",512-good);
 let input=std::fs::read_to_string(&args[1]).unwrap();let mut lines=input.lines();let n=130;
 let h0=read_matrix(&mut lines,"H(alpha=0)",n);let h1=read_matrix(&mut lines,"H(alpha=1)",n);let c=read_matrix(&mut lines,"C=H(alpha=1)^-1",n);
 assert_eq!(lines.next(),Some("PASS: exact CRT congruence and matched controls"));assert!(lines.next().is_none());
 for i in 0..n{for j in 0..n{assert_eq!(h0[i][j],h1[j][i]);}}
 assert_eq!(bmul(&h1,&c),eye(n));assert_eq!(bmul(&c,&h1),eye(n));assert!(verify(&c,true));
 println!("PASS: deterministic PLU lift qualification; no Jacobian verdict");
}
