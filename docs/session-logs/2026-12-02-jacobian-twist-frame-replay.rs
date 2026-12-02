//! Candidate, uncompiled at authoring. Exact deterministic #196/#226 replay.
type F=u16;
type Pt=Option<(F,F)>;
type Mat=Vec<Vec<F>>;
const P:Pt=Some((0,1));
#[derive(Clone,Copy)] struct K{n:u32,poly:F}
impl K{
 fn size(self)->F{1<<self.n}
 fn mul(self,mut a:F,mut b:F)->F{let mut z=0;while b!=0{if b&1!=0{z^=a;}b>>=1;a<<=1;if a&self.size()!=0{a^=self.poly;}}z}
 fn pow(self,mut a:F,mut n:F)->F{let mut z=1;while n!=0{if n&1!=0{z=self.mul(z,a);}n>>=1;a=self.mul(a,a);}z}
 fn div(self,a:F,b:F)->F{assert_ne!(b,0);self.mul(a,self.pow(b,self.size()-2))}
 fn sq(self,a:F)->F{self.mul(a,a)}
 fn qualify(self){for d in 1..=self.n/2{for low in 0..(1u16<<d){let g=(1u16<<d)|low;let mut h=self.poly;for i in (d..=self.n).rev(){if h&(1<<i)!=0{h^=g<<(i-d);}}assert_ne!(h,0,"reducible field");}}for a in 1..self.size(){assert_eq!(self.mul(a,self.div(1,a)),1);}}
 fn neg(self,p:Pt)->Pt{p.map(|(x,y)|(x,x^y))}
 fn add(self,p:Pt,q:Pt)->Pt{match(p,q){(None,q)|(q,None)=>q,(Some((x,y)),Some((u,v)))=>{let l=if x==u{if y!=v||x==0{return None;}x^self.div(y,x)}else{self.div(y^v,x^u)};let w=self.sq(l)^l^x^u;Some((w,self.mul(l,x^w)^w^y))}}}
 fn times(self,mut n:u32,mut q:Pt)->Pt{let mut r=None;while n!=0{if n&1!=0{r=self.add(r,q);}q=self.add(q,q);n>>=1;}r}
 fn frob(self,p:Pt)->Pt{p.map(|(x,y)|(self.sq(x),self.sq(y)))}
 fn c(self,p:Pt)->Pt{self.add(self.frob(p),self.neg(p))}
 fn cb(self,p:Pt)->Pt{self.neg(self.add(self.times(2,p),self.frob(p)))}
 fn on(self,p:Pt)->bool{p.map_or(true,|(x,y)|(self.sq(y)^self.mul(x,y))==(self.mul(self.sq(x),x)^1))}
 fn points(self)->Vec<Pt>{let mut a=vec![None];for x in 0..self.size(){for y in 0..self.size(){let p=Some((x,y));if self.on(p){a.push(p);}}}a}
 fn regular(self,p:Pt)->bool{p.is_some()&&p!=P}
 fn eval(self,d:usize,p:Pt)->Vec<F>{let(x,y)=p.expect("O");assert_ne!(x,0);let z=self.div(y^1,x);if d==3{return vec![1,x,z];}assert_eq!(d,15);let mut a=(0..=7).map(|i|self.pow(x,i)).collect::<Vec<_>>();a.extend((0..=5).map(|i|self.mul(self.pow(x,i),y)));a.push(z);a}
 fn mm(self,a:&Mat,b:&Mat)->Mat{assert_eq!(a[0].len(),b.len());let mut z=vec![vec![0;b[0].len()];a.len()];for i in 0..a.len(){for k in 0..b.len(){for j in 0..b[0].len(){z[i][j]^=self.mul(a[i][k],b[k][j]);}}}z}
 fn reduce(self,a:&mut Mat,n:usize)->usize{let mut row=0;for col in 0..n{if let Some(p)=(row..a.len()).find(|&i|a[i][col]!=0){a.swap(row,p);let v=self.div(1,a[row][col]);for x in &mut a[row]{*x=self.mul(*x,v);}let pivot=a[row].clone();for i in 0..a.len(){if i!=row{let v=a[i][col];if v!=0{for(x,&y)in a[i].iter_mut().zip(&pivot){*x^=self.mul(v,y);}}}}row+=1;}}row}
 fn rank(self,a:&Mat)->usize{if a.is_empty(){return 0;}let mut b=a.clone();self.reduce(&mut b,a[0].len())}
 fn inv(self,a:&Mat)->Mat{let n=a.len();let id=eye(n);let mut z=a.clone();for i in 0..n{z[i].extend_from_slice(&id[i]);}assert_eq!(self.reduce(&mut z,n),n);z.iter().map(|r|r[n..].to_vec()).collect()}
 fn mv(self,a:&Mat,b:&[F])->Vec<F>{a.iter().map(|r|r.iter().zip(b).fold(0,|s,(&x,&y)|s^self.mul(x,y))).collect()}
 fn values(self,b:&Mat,x:Pt,y:Pt)->Vec<F>{let a=self.eval(3,x);let c=self.eval(15,y);let mut v=vec![];for u in a{for &w in &c{v.push(self.mul(u,w));}}self.mv(b,&v)}
 fn pair(self,b:&Mat,x:Pt,y:Pt)->Option<(Vec<F>,Vec<F>)>{let(px,py)=(self.times(3,x),self.times(3,y));let qx=self.add(self.c(x),self.neg(self.times(5,y)));let qy=self.add(x,self.cb(y));if ![px,py,qx,qy].iter().all(|&p|self.regular(p)){return None;}Some((self.values(b,px,py),self.values(b,qx,qy)))}
}
fn eye(n:usize)->Mat{(0..n).map(|i|(0..n).map(|j|if i==j{1}else{0}).collect()).collect()}
fn tr(a:&Mat)->Mat{(0..a[0].len()).map(|j|a.iter().map(|r|r[j]).collect()).collect()}
fn plus(a:&Mat,b:&Mat)->Mat{a.iter().zip(b).map(|(x,y)|x.iter().zip(y).map(|(&u,&v)|u^v).collect()).collect()}
fn pi()->Mat{let mut l=include_str!("2026-12-02-jacobian-projector-execution-receipt.md").lines();assert!(l.by_ref().any(|x|x=="Pi 45 45"));(0..45).map(|_|{let r=l.next().unwrap();assert_eq!(r.len(),90);(0..45).map(|j|{let a=F::from_str_radix(&r[2*j..2*j+2],16).unwrap();assert!(a<=1);a}).collect()}).collect()}
fn cross(k:K,a:&[F],b:&[F])->usize{let mut n=0;for i in 0..5{for j in i+1..5{if k.mul(a[i],b[j])!=k.mul(a[j],b[i]){n+=1;}}}n}
fn main(){
 let k=K{n:7,poly:0x83};let h=K{n:9,poly:0x211};k.qualify();h.qualify();
 let p=pi();assert_eq!(k.rank(&p),5);assert_eq!(k.mm(&p,&p),p);
 let mut b=Mat::new();let mut ids=vec![];for j in 0..45{let mut a=b.clone();a.push(p.iter().map(|r|r[j]).collect());if k.rank(&a)>b.len(){b=a;ids.push(j);}}
 assert_eq!(b.len(),5);println!("basis_columns={:?} basis_rows={:?}",ids,b);
 let pts=k.points();assert_eq!(pts.len(),116);assert_eq!(pts.iter().filter(|&&p|p==k.frob(p)).count(),4);
 let mut triples=vec![];for &p in &pts{let q=k.times(3,p);assert!(pts.contains(&q)&&!triples.contains(&q));triples.push(q);assert_eq!(k.add(k.c(p),k.cb(p)),k.neg(q));assert_eq!(k.c(k.cb(p)),k.times(4,p));}
 let(mut ps,mut qs)=(Mat::new(),Mat::new());let mut chosen=vec![];let mut ledger=String::new();
 // Y=base-field Y, P=pole, Z=zero, D=dependent, A=accepted. Y outer, X inner.
 'frame:for (iy,&y) in pts.iter().enumerate(){for(ix,&x)in pts.iter().enumerate(){
 if y==k.frob(y){ledger.push('Y');continue;}let Some((p,q))=k.pair(&b,x,y)else{ledger.push('P');continue;};
 let z=p.iter().all(|&v|v==0);assert_eq!(z,q.iter().all(|&v|v==0));if z{ledger.push('Z');continue;}
 let(mut pp,mut qq)=(ps.clone(),qs.clone());pp.push(p.clone());qq.push(q.clone());let rp=k.rank(&pp);assert_eq!(rp,k.rank(&qq));if rp==ps.len(){ledger.push('D');continue;}
 ps=pp;qs=qq;chosen.push((iy,ix));ledger.push('A');println!("frame {} Y={} X={} p={:?} q={:?}",ps.len(),iy,ix,p,q);if ps.len()==5{break 'frame;}
 }}
 println!("frame_ledger={}",ledger);assert_eq!(ps.len(),5);
 let(p0,q0)=(tr(&ps),tr(&qs));let(ip,iq)=(k.inv(&p0),k.inv(&q0));assert_eq!(k.mm(&p0,&ip),eye(5));assert_eq!(k.mm(&q0,&iq),eye(5));
 let mut last=None;let mut ledger=String::new();
 'six:for(iy,&y)in pts.iter().enumerate(){for(ix,&x)in pts.iter().enumerate(){
 if y==k.frob(y){ledger.push('Y');continue;}let Some((p,q))=k.pair(&b,x,y)else{ledger.push('P');continue;};
 let(u,v)=(k.mv(&ip,&p),k.mv(&iq,&q));assert_eq!(u.iter().map(|&x|x==0).collect::<Vec<_>>(),v.iter().map(|&x|x==0).collect::<Vec<_>>());if u.contains(&0){ledger.push('D');continue;}
 assert!(!chosen.contains(&(iy,ix)));ledger.push('A');println!("frame 6 Y={} X={} p={:?} q={:?}",iy,ix,p,q);last=Some((u,v));break 'six;
 }}
 println!("sixth_ledger={}",ledger);let(u,v)=last.expect("no sixth");
 let mut d=vec![vec![0;5];5];for i in 0..5{d[i][i]=k.div(v[i],u[i]);}
 let mut c=k.mm(&k.mm(&q0,&d),&ip);let a=*c.iter().flatten().find(|&&x|x!=0).unwrap();for r in &mut c{for x in r{*x=k.div(*x,a);assert!(*x<=1);}}
 assert_eq!(k.rank(&c),5);let m=tr(&c);println!("C={:?} M={:?}",c,m);
 assert_eq!(k.mm(&k.mm(&m,&m),&m),eye(5));assert_eq!(k.rank(&plus(&m,&eye(5))),4);
 let mut comm=Mat::new();for i in 0..5{for j in 0..5{let mut e=vec![vec![0;5];5];e[i][j]=1;comm.push(plus(&k.mm(&m,&e),&k.mm(&e,&m)).into_iter().flatten().collect());}}assert_eq!(k.rank(&comm),16);
 println!("fixed_dim=1 centralizer_dim=9 charpoly=(t+1)(t^2+t+1)^2");
 let pts=h.points();assert_eq!(pts.len(),508);let(mut ny,mut pairs,mut failures,mut wrong_failures)=(0,0,0,0);let mut wrong=c.clone();wrong[0][0]^=1;
 for(iy,&y)in pts.iter().enumerate(){if !h.regular(h.times(3,y)){continue;}let(mut nx,mut rejected)=(0,0);
 for &x in &pts{let Some((p,q))=h.pair(&b,x,y)else{rejected+=1;continue;};failures+=cross(h,&q,&h.mv(&c,&p));wrong_failures+=cross(h,&q,&h.mv(&wrong,&p));nx+=1;pairs+=1;if nx==55{break;}}
 println!("grid Y={} accepted={} rejected={}",iy,nx,rejected);assert_eq!(nx,55);ny+=1;if ny==271{break;}
 }
 println!("grid_y={} pairs={} scalar_identities={} failures={} altered_matrix_failures={}",ny,pairs,pairs*10,failures,wrong_failures);
 assert_eq!(ny,271);assert_eq!(pairs,14905);assert_eq!(failures,0);assert!(wrong_failures>0);
 println!("PASS: bounded twist-frame replay (not a Jacobian verdict)");
}
