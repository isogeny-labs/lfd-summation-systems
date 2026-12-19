// Frozen-root, one-sided spectral row compression; no solver verdict.
include!("2026-12-18-jacobian-exact-feasibility-kernel.rs");

fn same_row(a:&Row,b:&Row)->bool {
    a.rhs.eq(&b.rhs)&&a.terms.len()==b.terms.len()&&
        a.terms.iter().all(|(j,z)|b.terms.get(j).is_some_and(|v|v.eq(z)))
}
fn round_row(root:&[Row],i:usize,n:usize,bounds:&[i64],shift:usize)->(Row,usize,Z){
    assert!(shift>0&&shift<4090);
    let shift=u64::try_from(shift).expect("bounded shift fits u64");
    let q=Z::pow2(shift);let half=Z::pow2(shift-1);
    let mut expected=Row::empty(0);
    let mut error=Z::n(0);
    let mut corrections=Vec::new();
    let mut local=Vec::new();
    for (&j,a) in &root[i].terms{
        let b=bounds[j];assert!(b>=0);
        assert!(same_row(&root[2*j],&Row::unit(j,1,-b)));
        assert!(same_row(&root[2*j+1],&Row::unit(j,-1,-b)));
        let c=a.add(&half).floor(&q);
        let e=c.mul(&q).sub(a);
        let negative=e.cmp(&Z::n(0))==Ordering::Less;
        let magnitude=if negative{negz(&e)}else{e};
        assert!(magnitude.cmp(&half)!=Ordering::Greater);
        error=error.add(&magnitude.mul(&Z::n(b)));
        expected.add(j,c);
        if nz(&magnitude){corrections.push((2*j+usize::from(negative),magnitude));}
    }
    expected.rhs=root[i].rhs.sub(&error).ceil(&q);
    let mut combine=vec![(i,Z::n(1))];
    for group in corrections.chunks(FANIN){
        let row=derive(root,&local,&Derive::Combine(group.to_vec()),n).unwrap();
        combine.push((root.len()+local.len(),Z::n(1)));local.push(row);
    }
    let row=derive(root,&local,&Derive::Combine(combine),n).unwrap();
    let id=root.len()+local.len();local.push(row);
    let row=derive(root,&local,&Derive::DivideCeil(id,q),n).unwrap();
    assert!(same_row(&row,&expected));
    (row,local.len()+1,error)
}

#[test]fn spectral_rounding_matched_controls(){
    for (a,b) in [(7,1),(7,5),(-7,1),(-7,5),(6,-3),(-6,-3)]{
        let root=vec![Row::unit(0,1,-2),Row::unit(0,-1,-2),Row::unit(0,a,b)];
        let (r,_,_)=round_row(&root,2,1,&[2],2);
        for x in -2..=2{
            if a*x>=b{assert!(r.slack(&[x]).cmp(&Z::n(0))!=Ordering::Less);}
        }
        if a==7&&b==1{assert!(r.slack(&[0]).cmp(&Z::n(0))!=Ordering::Less);}
    }
}
#[test]fn spectral_rounding_frozen_3_17(){
    let r=roots(3,17,&archived_table());
    assert_eq!((r.n,r.rows.len(),r.spectra),(149,59941,59811));
    let bounds:Vec<i64>=(0..130).map(|j|if j%2==0{8}else{6}).collect();
    let mut total=0;let mut max_bits=0;
    for i in r.spectra..r.rows.len(){
        let (row,steps,e)=round_row(&r.rows,i,r.n,&bounds,790);
        assert!(e.cmp(&Z::pow2(790).mul(&Z::n(455)))!=Ordering::Greater);
        total+=steps;
        max_bits=max_bits.max(bits(&row.rhs));
        for z in row.terms.values(){max_bits=max_bits.max(bits(z));}
    }
    assert!(total<=910&&max_bits<=24);
    println!("spectral_rows=130 replay_steps={} max_bits={} scale=2^790; no infeasibility verdict",total,max_bits);
}
