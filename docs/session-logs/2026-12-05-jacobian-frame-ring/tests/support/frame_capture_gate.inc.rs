// Included ONLY inside custody in a generated copy of the pinned integrated
// control. The original verifier and producer remain unchanged. No target.
#[derive(Clone,Copy,Debug,PartialEq,Eq)]
enum CaptureWait { Exit(i32), Signal(i32) }
#[derive(Clone,Copy,Debug,PartialEq,Eq)]
enum Closure { Unknown, NaturalEmpty, CancelledEmpty }
#[derive(Clone,Copy)]
struct CaptureEvidence {
    eof: bool,
    overflow: bool,
    io_error: bool,
    timed_out: bool,
    direct: Option<CaptureWait>,
    closure: Closure,
}
impl CaptureEvidence {
    // These flags must be sticky independent parent observations. In particular,
    // cleanup overflow may not erase a prior timeout. NaturalEmpty must be
    // established by the separately reviewed containment mechanism, not EOF.
    fn clean(&self) -> bool {
        self.eof && !self.overflow && !self.io_error && !self.timed_out &&
        self.direct == Some(CaptureWait::Exit(0)) &&
        self.closure == Closure::NaturalEmpty
    }
}
// A full-receipt-only candidate. Reject before the legacy fixture adapter
// constructs its receipt; partial row evidence is a separate obligation.
// Both the receipt digest and arithmetic replay receive this SAME borrowed slice.
fn gated_fixture(bytes: &[u8], evidence: CaptureEvidence) -> Option<Integrated> {
    if !evidence.clean() { return None; }
    Some(check(bytes, Observed::Exit(0), 15))
}
fn clean_fixture() -> CaptureEvidence {
    CaptureEvidence { eof:true, overflow:false, io_error:false, timed_out:false,
        direct:Some(CaptureWait::Exit(0)), closure:Closure::NaturalEmpty }
}
#[test]
fn capture_gate_exact_cap_matched() {
    let s=fixture_stream(&pins(false));
    let cap=s.len();
    assert!(cap<=4096);
    assert_eq!(gated_fixture(&s,clean_fixture()).unwrap().boundary,Boundary::Complete);
    let mut extended=s.clone(); extended.push(0);
    let retained=&extended[..cap];
    assert_eq!(retained,s.as_slice());
    assert_eq!(check(retained,Observed::Exit(0),15).boundary,Boundary::Complete);
    assert!(gated_fixture(retained,CaptureEvidence{overflow:true,eof:false,..clean_fixture()}).is_none());
    // Even a mistakenly asserted EOF does not erase the overflow.
    assert!(gated_fixture(retained,CaptureEvidence{overflow:true,..clean_fixture()}).is_none());
    // Same extended stream with enough capacity: no capture loss, but the
    // existing arithmetic/wire replay must reject the trailing byte.
    assert_eq!(gated_fixture(&extended,clean_fixture()).unwrap().boundary,Boundary::Rejected);
}
#[test]
fn capture_gate_timeout_and_cleanup_are_distinct() {
    let s=fixture_stream(&pins(false));
    let e=CaptureEvidence{timed_out:true,..clean_fixture()};
    assert!(gated_fixture(&s,e).is_none());
    let both=CaptureEvidence{overflow:true,..e};
    assert!(both.timed_out && both.overflow);
    assert!(gated_fixture(&s,both).is_none());
    assert!(gated_fixture(&s,CaptureEvidence{closure:Closure::CancelledEmpty,..clean_fixture()}).is_none());
}
#[test]
fn capture_gate_independent_evidence_required() {
    let s=fixture_stream(&pins(false));
    for e in [
        CaptureEvidence{eof:false,..clean_fixture()},
        CaptureEvidence{io_error:true,..clean_fixture()},
        CaptureEvidence{direct:None,..clean_fixture()},
        CaptureEvidence{direct:Some(CaptureWait::Exit(7)),..clean_fixture()},
        CaptureEvidence{direct:Some(CaptureWait::Signal(9)),..clean_fixture()},
        CaptureEvidence{closure:Closure::Unknown,..clean_fixture()},
    ] {
        assert!(gated_fixture(&s,e).is_none());
    }
}
