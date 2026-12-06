// Append-only test fragment for parity_multivariate_scratch.rs.
// Compile the concatenated source, never this fragment in isolation.
// New fixed scratch test; no frozen inputs, no execution admission.
#[test]
fn independent_hull_literals() {
    // Direct literal coordinates, not computed via hull(), vertices(),
    // mixed-radix arithmetic, or support extrema.
    let expected: [(&[Point], &[Point]); 6] = [
        (&[], &[]),
        (&[[0,0]], &[[0,0]]),
        (&[[2,3]], &[[2,3]]),
        (&[[0,2],[2,0]], &[[0,0],[0,1],[0,2],[1,0],[1,1],[1,2],[2,0],[2,1],[2,2]]),
        (&[[0,0],[0,1],[1,0],[1,1]], &[[0,0],[0,1],[1,0],[1,1]]),
        (&[[0,0],[1,1],[3,3]], &[[0,0],[0,1],[0,2],[0,3],[1,0],[1,1],[1,2],[1,3],
          [2,0],[2,1],[2,2],[2,3],[3,0],[3,1],[3,2],[3,3]]),
    ];
    for (support, literal) in expected {
        assert_eq!(vertices(support).unwrap().as_slice(), literal);
    }

    let h = u64::MAX;
    let base: [Point;3] = [[0,0],[0,2],[1,0]];
    let translated: [Point;3] = [[h-1,h-2],[h-1,h],[h,h-2]];
    let swapped: [Point;3] = [[0,0],[0,1],[2,0]];
    let expected: [(&[Point], &[Point], [u16;6], [u16;6]);3] = [
        (&base, &[[0,0],[0,1],[0,2],[1,0],[1,1],[1,2]],
          [3,0,6,8,0,16], [1,5,4,8,32,0]),
        (&translated, &[[h-1,h-2],[h-1,h-1],[h-1,h],[h,h-2],[h,h-1],[h,h]],
          [3,0,6,8,0,16], [1,5,4,8,32,0]),
        (&swapped, &[[0,0],[0,1],[1,0],[1,1],[2,0],[2,1]],
          [5,2,0,0,20,8], [1,2,17,32,16,0]),
    ];
    for (support,literal,forward,reverse) in expected {
        assert_eq!(vertices(support).unwrap().as_slice(),literal);
        let row=run(support,36).unwrap();
        assert_eq!((row.n,row.k,row.meter.slots,row.meter.edges),(6,1,36,12));
        assert_eq!(&row.forward[..6], &forward);
        assert_eq!(&row.reverse[..6], &reverse);
        assert_eq!(&row.partition[..6], &[1,2,4,8,16,32]);
        assert!(row.forward[6..].iter().all(|&x| x==0));
        assert!(row.reverse[6..].iter().all(|&x| x==0));
        assert!(row.partition[6..].iter().all(|&x| x==0));
        assert_eq!(determinant(6,&row.forward),15);
        assert_eq!(block_product(&row),15);
        let err=run(support,35).unwrap_err();
        assert_eq!((err.0,err.1.slots),(Stop::SlotCap,35));
    }
}
