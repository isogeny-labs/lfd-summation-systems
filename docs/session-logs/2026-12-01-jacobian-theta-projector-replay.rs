//! Frozen toy projector replay candidate; NOT compiled or executed.
//! F256 byte: low nibble F16 coefficient of 1, high nibble coefficient of b.
type F=u8;
type Mat=Vec<Vec<F>>;
type Pt=Option<(F,F)>;
const P:Pt=Some((0,1));
fn m4(mut a:F,mut b:F)->F{
 let mut r=0;for _ in 0..4{if b&1!=0{r^=a;}b>>=1;a<<=1;if a&16!=0{a^=0x19;}}r
}
fn mul(a:F,b:F)->F{
 let(x,y,u,v)=(a&15,a>>4,b&15,b>>4);let t=m4(y,v);
 (m4(x,u)^m4(t,2))|((m4(x,v)^m4(y,u)^t)<<4)
}
fn pow(mut a:F,mut n:u16)->F{let mut r=1;while n!=0{if n&1!=0{r=mul(r,a);}a=mul(a,a);n>>=1;}r}
fn div(a:F,b:F)->F{assert_ne!(b,0);mul(a,pow(b,254))}
fn sq(a:F)->F{mul(a,a)}
fn neg(q:Pt)->Pt{q.map(|(x,y)|(x,x^y))}
fn add(a:Pt,b:Pt)->Pt{
 match(a,b){
 (None,q)|(q,None)=>q,
 (Some((x,y)),Some((u,v)))=>{
 let l=if x==u{if y!=v||x==0{return None;}x^div(y,x)}else{div(y^v,x^u)};
 let w=sq(l)^l^x^u;Some((w,mul(l,x^w)^w^y))
 }}}
fn times(mut n:u32,mut q:Pt)->Pt{let mut r=None;while n>0{if n&1!=0{r=add(r,q);}q=add(q,q);n>>=1;}r}
fn frob(q:Pt)->Pt{q.map(|(x,y)|(sq(x),sq(y)))}
fn c(q:Pt)->Pt{add(frob(q),neg(q))}
fn on(q:Pt)->bool{q.map_or(true,|(x,y)|(sq(y)^mul(x,y))==(mul(sq(x),x)^1))}
fn enumerate()->Vec<Pt>{let mut v=vec![None];for x in 0u16..256{for y in 0u16..256{
 let q=Some((x as F,y as F));if on(q){v.push(q);}
 }}v}
fn basis(d:usize,q:Pt)->Vec<F>{
 let(x,y)=q.expect("pole O");assert_ne!(x,0);
 let z=div(y^1,x);if d==3{return vec![1,x,z];}
 assert_eq!(d,15);let mut v=(0..=7).map(|i|pow(x,i)).collect::<Vec<_>>();
 v.extend((0..=5).map(|i|mul(pow(x,i),y)));v.push(z);v
}
fn raw(d:usize,r:Pt,q:Pt)->F{
 let(a,b)=neg(r).expect("nonzero R");let(x,y)=q.expect("pole O");
 let l=y^b^mul(a^div(b,a),x^a);
 let j=y^1^mul(div(b^1,a),x);let v=x^div(1,a);
 div(mul(pow(l,(d/3)as u16),v),j)
}
fn lift(d:usize,r:Pt,q:Pt)->F{if r.is_none(){1}else{div(raw(d,r,q),raw(d,r,r))}}
fn zeros(n:usize,m:usize)->Mat{vec![vec![0;m];n]}
fn eye(n:usize)->Mat{let mut a=zeros(n,n);for i in 0..n{a[i][i]=1;}a}
fn plus(a:&Mat,b:&Mat)->Mat{assert_eq!(a.len(),b.len());a.iter().zip(b).map(|(x,y)|{assert_eq!(x.len(),y.len());x.iter().zip(y).map(|(&u,&v)|u^v).collect()}).collect()}
fn mm(a:&Mat,b:&Mat)->Mat{
 assert_eq!(a[0].len(),b.len());let mut r=zeros(a.len(),b[0].len());
 for i in 0..a.len(){for k in 0..b.len(){if a[i][k]!=0{for j in 0..b[0].len(){r[i][j]^=mul(a[i][k],b[k][j]);}}}}r
}
fn kron(a:&Mat,b:&Mat)->Mat{
 let mut r=zeros(a.len()*b.len(),a[0].len()*b[0].len());
 for i in 0..a.len(){for j in 0..a[0].len(){for k in 0..b.len(){for l in 0..b[0].len(){
 r[i*b.len()+k][j*b[0].len()+l]=mul(a[i][j],b[k][l]);
 }}}}r
}
fn reduce(a:&mut Mat,n:usize)->usize{
 let mut row=0;for col in 0..n{if let Some(p)=(row..a.len()).find(|&i|a[i][col]!=0){
 a.swap(row,p);let inv=div(1,a[row][col]);for v in &mut a[row]{*v=mul(*v,inv);}
 let pivot=a[row].clone();for i in 0..a.len(){if i!=row{let t=a[i][col];
 if t!=0{for(v,&w)in a[i].iter_mut().zip(&pivot){*v^=mul(t,w);}}}}
 row+=1;}}row
}
fn rank(a:&Mat)->usize{let mut b=a.clone();reduce(&mut b,a[0].len())}
fn fit(a:&Mat,b:&Mat)->Option<Mat>{
 let n=a[0].len();assert_eq!(a.len(),b.len());
 let mut z=a.iter().zip(b).map(|(x,y)|{let mut r=x.clone();r.extend(y.iter().copied());r}).collect::<Mat>();
 if reduce(&mut z,n)!=n{return None;}
 if z[n..].iter().any(|r|r[n..].iter().any(|&v|v!=0)){return None;}
 Some(z[..n].iter().map(|r|r[n..].to_vec()).collect())
}
fn eval(d:usize,pts:&[Pt])->Mat{pts.iter().map(|&q|basis(d,q)).collect()}
fn direct(d:usize,r:Pt,pts:&[Pt],weighted:bool)->Mat{pts.iter().map(|&q|{
 let f=if weighted{lift(d,r,q)}else{1};basis(d,add(q,r)).into_iter().map(|x|mul(f,x)).collect()
 }).collect()}
fn replay(d:usize,r:Pt,pool:&[Pt])->Mat{
 let a=eval(d,&pool[..d+1]);let b=direct(d,r,&pool[..d+1],true);
 let m=fit(&a,&b).expect("inconsistent multiplier/interpolation");
 let h=&pool[d+1..2*(d+1)];assert_eq!(mm(&eval(d,h),&m),direct(d,r,h,true));
 let mut bad=m.clone();bad[0][0]^=1;assert_ne!(mm(&eval(d,h),&bad),direct(d,r,h,true));m
}
fn avg(a:&Mat)->Mat{plus(&plus(&eye(a.len()),a),&mm(a,a))}
fn col(a:&Mat,j:usize)->Mat{a.iter().map(|r|vec![r[j]]).collect()}
fn dump(name:&str,a:&Mat){println!("{} {} {}",name,a.len(),a[0].len());for r in a{println!("{}",r.iter().map(|v|format!("{:02x}",v)).collect::<Vec<_>>().join(""));}}
fn main(){
 for a in 1u16..256{assert_eq!(mul(a as F,div(1,a as F)),1);}
 let points=enumerate();assert_eq!(points.len(),288);
 let tors=points.iter().copied().filter(|&q|times(3,q).is_none()).collect::<Vec<_>>();
 assert_eq!(tors.len(),9);assert_eq!(tors[0],None);
 for &q in &tors{assert!(on(c(q)));assert!(tors.contains(&c(q)));}
 let pool=points.iter().copied().filter(|&q|!tors.contains(&q)&&!tors.contains(&add(q,P))).collect::<Vec<_>>();
 assert_eq!(pool.len(),270);
 println!("torsion={:?}\ntraining3={:?}\nheld3={:?}\ntraining15={:?}\nheld15={:?}",tors,&pool[..4],&pool[4..8],&pool[..16],&pool[16..32]);
 println!("excluded={:?}",points.iter().filter(|q|!pool.contains(q)).collect::<Vec<_>>());
 let a=tors.iter().map(|&q|replay(3,c(q),&pool)).collect::<Vec<_>>();
 let b=tors.iter().map(|&q|replay(15,q,&pool)).collect::<Vec<_>>();
 let d=(0..9).map(|i|kron(&a[i],&b[i])).collect::<Vec<_>>();
 assert_eq!(d[0],eye(45));let mut pi=zeros(45,45);
 for i in 0..9{
 dump(&format!("A{}",i),&a[i]);dump(&format!("B{}",i),&b[i]);pi=plus(&pi,&d[i]);
 for j in 0..9{let k=tors.iter().position(|&q|q==add(tors[i],tors[j])).unwrap();
 assert_eq!(mm(&d[i],&d[j]),d[k],"group law {} {}",i,j);}
 let k=tors.iter().position(|&q|q==frob(tors[i])).unwrap();
 let f=d[i].iter().map(|r|r.iter().map(|&v|sq(v)).collect()).collect::<Mat>();
 assert_eq!(f,d[k],"Frobenius covariance {}",i);
 let x=&pool[4..8];let y=&pool[16..32];
 let ev=kron(&eval(3,x),&eval(15,y));
 let want=kron(&direct(3,c(tors[i]),x,true),&direct(15,tors[i],y,true));
 assert_eq!(mm(&ev,&d[i]),want);
 }
 assert_eq!(rank(&pi),5);assert_eq!(mm(&pi,&pi),pi);
 assert!(pi.iter().flatten().all(|&v|v==0||v==1));dump("Pi",&pi);
 let u=1;let v=(1..9).find(|&i|tors[i]!=tors[u]&&tors[i]!=neg(tors[u])).unwrap();
 let pg=avg(&d[u]);let ph=avg(&d[v]);assert_eq!(rank(&pg),15);assert_ne!(pg,pi);assert_eq!(mm(&pg,&ph),pi);
 let pa=avg(&a[u]);assert_eq!(rank(&pa),1);
 let j=(0..3).find(|&j|pa.iter().any(|r|r[j]!=0)).unwrap();let mut e=col(&pa,j);
 let first=e.iter().find(|r|r[0]!=0).unwrap()[0];for row in &mut e{row[0]=div(row[0],first);}
 let e1=mm(&a[v],&e);let e2=mm(&a[v],&e1);
 let frame=(0..3).map(|i|vec![e[i][0],e1[i][0],e2[i][0]]).collect::<Mat>();
 let eta=vec![fit(&frame,&eye(3)).unwrap()[0].clone()];
 let q=avg(&b[u]);assert_eq!(rank(&q),5);
 let l=plus(&plus(&kron(&e,&q),&kron(&e1,&mm(&b[v],&q))),&kron(&e2,&mm(&mm(&b[v],&b[v]),&q)));
 let r=mm(&kron(&eta,&q),&ph);assert_eq!(mm(&l,&r),pi);assert_eq!(mm(&r,&l),q);
 dump("L_ambient",&l);dump("R_ambient",&r);
 let rr=c(tors[u]);let scale=raw(3,rr,rr);assert_ne!(scale,0);assert_ne!(scale,1);
 let unnormalized=a[u].iter().map(|row|row.iter().map(|&x|mul(x,scale)).collect()).collect::<Mat>();
 assert_ne!(unnormalized,a[u]);
 let tr=&pool[..4];let ho=&pool[4..8];
 if let Some(m)=fit(&eval(3,tr),&direct(3,rr,tr,false)){assert_ne!(mm(&eval(3,ho),&m),direct(3,rr,ho,false));}
 println!("PASS: frozen split projector replay (not a twist or Jacobian verdict)");
}
