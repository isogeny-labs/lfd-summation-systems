//! Replacement qualification candidate derived from frame_os_custody.rs.
//! No target dispatch, no containment claim. Stop preserves initiating cause.
//! Do not treat a process group as a containment boundary. The direct child
//! stays unreaped until stdout EOF or a group-kill request, so the PGID
//! cannot be recycled through reaping that child during the kill request.
#![cfg(all(target_os = "linux", target_arch = "x86_64"))]
use std::io::{self, Read};
use std::os::fd::AsRawFd;
use std::os::unix::process::{CommandExt, ExitStatusExt};
use std::process::{Command, Stdio, ExitStatus};
use std::time::{Duration, Instant};
use std::thread;

extern "C" {
    fn fcntl(fd: i32, cmd: i32, ...) -> i32;
    fn kill(pid: i32, sig: i32) -> i32;
}
const F_GETFL: i32 = 3;
const F_SETFL: i32 = 4;
const O_NONBLOCK: i32 = 0x800;
const SIGKILL: i32 = 9;

#[derive(Debug, PartialEq, Eq)]
enum Stop { Exit(i32), Signal(i32), Timeout, Overflow, Io }
#[derive(Debug)]
struct Capture {
    bytes: Vec<u8>,
    eof: bool,
    stop: Stop,
    direct_status: Option<ExitStatus>,
    group_kill_sent: bool,
    faults: Faults,
}
#[derive(Debug, Default)]
struct Faults { timed_out: bool, overflow: bool, io_error: bool }
impl Faults {
    fn note(&mut self, cause: &Stop) {
        match cause { Stop::Timeout => self.timed_out = true,
            Stop::Overflow => self.overflow = true, Stop::Io => self.io_error = true,
            _ => {} }
    }
}
impl Capture {
    // Necessary stream/status condition ONLY; no claim of descendant closure.
    fn stream_clean(&self) -> bool {
        self.eof && !self.faults.timed_out && !self.faults.overflow && !self.faults.io_error
            && matches!(self.direct_status, Some(s) if s.success())
    }
}
fn observe(s: ExitStatus) -> Stop {
    match s.code() { Some(n) => Stop::Exit(n), None => Stop::Signal(s.signal().unwrap_or(-1)) }
}
fn capture(script: &str, limit: Duration, cap: usize) -> io::Result<Capture> {
    // Fixtures are fixed shell strings supplied by tests, not target inputs.
    assert!(cap <= 4096);
    let mut child = Command::new("/bin/sh").arg("-c").arg(script)
        .stdin(Stdio::null()).stdout(Stdio::piped()).stderr(Stdio::null())
        .process_group(0).spawn()?;
    let mut pipe = child.stdout.take().unwrap();
    let fd = pipe.as_raw_fd();
    let flags = unsafe { fcntl(fd, F_GETFL) };
    let nonblock = flags >= 0 && unsafe { fcntl(fd, F_SETFL, flags | O_NONBLOCK) } >= 0;
    let pgid = i32::try_from(child.id()).unwrap();
    let deadline = Instant::now() + limit;
    let mut bytes = Vec::with_capacity(cap);
    let mut eof = false;
    let mut stop = if nonblock { None } else { Some(Stop::Io) };
    let mut faults = Faults::default();
    if let Some(ref cause) = stop { faults.note(cause); }
    let mut status = None;
    let mut group_kill_sent = false;
    let mut scratch = [0u8; 256];
    // No blocking wait; never reap the group leader before issuing kill.
    while stop.is_none() {
        if Instant::now() >= deadline { faults.note(&Stop::Timeout); stop = Some(Stop::Timeout); break; }
        if !eof {
            let nmax = scratch.len().min(cap - bytes.len() + 1);
            match pipe.read(&mut scratch[..nmax]) {
                Ok(0) => eof = true,
                Ok(n) if n > cap - bytes.len() => {
                    bytes.extend_from_slice(&scratch[..cap-bytes.len()]);
                    faults.note(&Stop::Overflow);
                    stop = Some(Stop::Overflow);
                    break;
                }
                Ok(n) => bytes.extend_from_slice(&scratch[..n]),
                Err(e) if matches!(e.kind(), io::ErrorKind::WouldBlock | io::ErrorKind::Interrupted) => {},
                Err(_) => { faults.note(&Stop::Io); stop = Some(Stop::Io); break; }
            }
        }
        // EOF proves no current writer remains on this anonymous pipe, not
        // that every descendant has terminated. No leader reap before EOF.
        if eof {
            match child.try_wait() {
                Ok(Some(s)) => { stop = Some(observe(s)); status = Some(s); break; }
                Ok(None) => {},
                Err(_) => { faults.note(&Stop::Io); stop = Some(Stop::Io); break; }
            }
        }
        thread::sleep(Duration::from_millis(2));
    }
    if status.is_none() {
        group_kill_sent = unsafe { kill(-pgid, SIGKILL) } == 0;
        // Direct-child kill is fallback only. Neither signal certifies
        // termination of descendants that have escaped the process group.
        if !group_kill_sent { let _ = child.kill(); }
        let cleanup = Instant::now() + Duration::from_secs(2);
        // Drain only while bounded, and never call an overflowed stream EOF.
        while Instant::now() < cleanup {
            if !eof && nonblock && !faults.overflow && !faults.io_error {
                let nmax = scratch.len().min(cap - bytes.len() + 1);
                match pipe.read(&mut scratch[..nmax]) {
                    Ok(0) => eof = true,
                    Ok(n) if n > cap - bytes.len() => {
                        bytes.extend_from_slice(&scratch[..cap-bytes.len()]);
                        faults.note(&Stop::Overflow);
                    }
                    Ok(n) => bytes.extend_from_slice(&scratch[..n]),
                    Err(e) if matches!(e.kind(), io::ErrorKind::WouldBlock | io::ErrorKind::Interrupted) => {},
                    Err(_) => { faults.note(&Stop::Io); }
                }
            }
            if status.is_none() { match child.try_wait() {
                Ok(Some(s)) => status = Some(s), Ok(None) => {},
                Err(_) => faults.note(&Stop::Io),
            } }
            if status.is_some() && (eof || faults.overflow || faults.io_error || !nonblock) { break; }
            thread::sleep(Duration::from_millis(2));
        }
    }
    // Dropping the sole parent read handle prevents later mutation of Vec.
    // If no EOF or direct status, no full stream receipt may be issued.
    drop(pipe);
    Ok(Capture { bytes, eof, stop: stop.unwrap(), direct_status: status, group_kill_sent, faults })
}
fn run(s: &str) -> Capture { capture(s, Duration::from_secs(3), 4096).unwrap() }

#[test]
fn actual_exit_and_signal() {
    let ok = run("printf 'abc'");
    assert_eq!(ok.stop, Stop::Exit(0));
    assert!(ok.eof && ok.direct_status.unwrap().success());
    assert_eq!(ok.bytes, b"abc");
    let bad = run("printf 'abc'; exit 7");
    assert_eq!(bad.stop, Stop::Exit(7)); assert!(bad.eof);
    assert_eq!(bad.direct_status.unwrap().code(), Some(7));
    let sig = run("printf 'abc'; kill -TERM $$");
    assert_eq!(sig.stop, Stop::Signal(15)); assert!(sig.eof);
    assert_eq!(sig.direct_status.unwrap().signal(), Some(15));
}
#[test]
fn leader_exit_is_not_stream_eof() {
    let c = run("printf 'prefix'; (sleep 0.2; printf 'suffix') & exit 0");
    assert_eq!(c.stop, Stop::Exit(0)); assert!(c.eof);
    assert_eq!(c.bytes, b"prefixsuffix");
}
#[test]
fn group_timeout_retains_finalized_prefix() {
    let c = capture("printf 'prefix'; (sleep 30; printf 'suffix') & wait",
        Duration::from_secs(1), 4096).unwrap();
    assert_eq!(c.stop, Stop::Timeout);
    assert!(c.group_kill_sent && c.eof);
    assert_eq!(c.bytes, b"prefix");
    assert!(c.direct_status.is_some());
    assert_eq!(c.direct_status.unwrap().signal(), Some(SIGKILL));
}
#[test]
fn cap_refuses_full_receipt() {
    let c = capture("printf '123456789'; sleep 30", Duration::from_secs(3), 8).unwrap();
    assert_eq!(c.stop, Stop::Overflow); assert!(!c.eof);
    assert_eq!(c.bytes, b"12345678");
    assert!(c.group_kill_sent && c.direct_status.is_some());
}

#[test]
fn actual_exact_cap_and_extra_byte() {
    let exact = capture("printf '12345678'", Duration::from_secs(3), 8).unwrap();
    assert!(exact.stream_clean());
    let extra = capture("printf '123456789'", Duration::from_secs(3), 8).unwrap();
    assert_eq!(exact.bytes, extra.bytes);
    assert!(extra.faults.overflow && !extra.stream_clean());
    assert!(!extra.faults.timed_out);
}
#[test]
fn cleanup_faults_do_not_erase_initiating_timeout() {
    // Deterministic state-transition control, not an OS scheduling experiment.
    let first = Stop::Timeout;
    let mut f = Faults::default();
    f.note(&first);
    f.note(&Stop::Overflow);
    f.note(&Stop::Io);
    assert_eq!(first, Stop::Timeout);
    assert!(f.timed_out && f.overflow && f.io_error);
    let actual = capture("printf 'prefix'; sleep 30", Duration::from_secs(1), 8).unwrap();
    assert_eq!(actual.stop, Stop::Timeout);
    assert!(actual.faults.timed_out && !actual.stream_clean());
}
#[test]
fn clean_stream_does_not_certify_closed_stdout_descendant() {
    // A private, bounded filesystem handshake: the descendant can write the
    // marker only after capture has returned and the parent releases it.
    // It closes the inherited stdout first. No setsid or cgroup migration.
    use std::fs;
    use std::os::unix::fs::DirBuilderExt;
    let dir = format!("/tmp/jacobian-sticky-custody-{}", std::process::id());
    fs::DirBuilder::new().mode(0o700).create(&dir).unwrap();
    struct Cleanup(String);
    impl Drop for Cleanup { fn drop(&mut self) { let _ = fs::remove_dir_all(&self.0); } }
    let _cleanup = Cleanup(dir.clone());
    let script = format!("printf 'abc'; (exec >/dev/null 2>&1; i=0; while [ ! -f {0}/release ] && [ $i -lt 100 ]; do i=$((i+1)); sleep 0.02; done; if [ -f {0}/release ]; then printf live > {0}/marker; fi) & exit 0", dir);
    let c = capture(&script, Duration::from_secs(3), 8).unwrap();
    assert!(c.stream_clean());
    assert!(!std::path::Path::new(&format!("{dir}/marker")).exists());
    fs::write(format!("{dir}/release"), b"go").unwrap();
    let deadline = Instant::now() + Duration::from_secs(3);
    loop {
        if fs::read(format!("{dir}/marker")).ok().as_deref() == Some(b"live") { break; }
        assert!(Instant::now() < deadline, "closed-output descendant marker not observed");
        thread::sleep(Duration::from_millis(10));
    }
    // A necessary clean-stream predicate is true, yet descendant activity
    // occurred strictly after return. Never map stream_clean to NaturalEmpty.
}
