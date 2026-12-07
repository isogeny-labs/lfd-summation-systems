//! Deterministic Linux x86_64 OS boundary controls only. No target dispatch.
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
    let mut status = None;
    let mut group_kill_sent = false;
    let mut scratch = [0u8; 256];
    // No blocking wait; never reap the group leader before issuing kill.
    while stop.is_none() {
        if Instant::now() >= deadline { stop = Some(Stop::Timeout); break; }
        if !eof {
            let nmax = scratch.len().min(cap - bytes.len() + 1);
            match pipe.read(&mut scratch[..nmax]) {
                Ok(0) => eof = true,
                Ok(n) if n > cap - bytes.len() => {
                    bytes.extend_from_slice(&scratch[..cap-bytes.len()]);
                    stop = Some(Stop::Overflow);
                    break;
                }
                Ok(n) => bytes.extend_from_slice(&scratch[..n]),
                Err(e) if matches!(e.kind(), io::ErrorKind::WouldBlock | io::ErrorKind::Interrupted) => {},
                Err(_) => { stop = Some(Stop::Io); break; }
            }
        }
        // EOF proves no current writer remains on this anonymous pipe, not
        // that every descendant has terminated. No leader reap before EOF.
        if eof {
            match child.try_wait() {
                Ok(Some(s)) => { stop = Some(observe(s)); status = Some(s); break; }
                Ok(None) => {},
                Err(_) => { stop = Some(Stop::Io); break; }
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
            if !eof && nonblock && stop != Some(Stop::Overflow) {
                let nmax = scratch.len().min(cap - bytes.len() + 1);
                match pipe.read(&mut scratch[..nmax]) {
                    Ok(0) => eof = true,
                    Ok(n) if n > cap - bytes.len() => {
                        bytes.extend_from_slice(&scratch[..cap-bytes.len()]);
                        stop = Some(Stop::Overflow);
                    }
                    Ok(n) => bytes.extend_from_slice(&scratch[..n]),
                    Err(e) if matches!(e.kind(), io::ErrorKind::WouldBlock | io::ErrorKind::Interrupted) => {},
                    Err(_) => { stop = Some(Stop::Io); }
                }
            }
            if status.is_none() { if let Ok(Some(s)) = child.try_wait() { status = Some(s); } }
            if status.is_some() && (eof || stop == Some(Stop::Overflow) || !nonblock) { break; }
            thread::sleep(Duration::from_millis(2));
        }
    }
    // Dropping the sole parent read handle prevents later mutation of Vec.
    // If no EOF or direct status, no full stream receipt may be issued.
    drop(pipe);
    Ok(Capture { bytes, eof, stop: stop.unwrap(), direct_status: status, group_kill_sent })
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
