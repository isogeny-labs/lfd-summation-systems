"""Optional zero-dependency native Rust bridge for `csd/ic_bounds_msum.py`.

Auto-compiles `rust/ic_msum_accel/src/lib.rs` into an ephemeral user cache
outside the repository when `rustc` is available, and falls back transparently
to pure Python if `LFD_NO_MSUM_ACCEL=1` is set or `rustc` is absent.
"""
from __future__ import annotations

import ctypes
import fcntl
import hashlib
import os
import platform
import shutil
import subprocess
import sys
import tempfile

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
_RUST_SRC = os.path.join(os.path.dirname(_HERE), "rust", "ic_msum_accel", "src", "lib.rs")

_LIB = None
_TRIED = False


def _ext() -> str:
    if sys.platform == "darwin":
        return ".dylib"
    if sys.platform.startswith("win"):
        return ".dll"
    return ".so"


def _cache_dir() -> str:
    base = os.environ.get("XDG_CACHE_HOME") or os.path.join(os.path.expanduser("~"), ".cache")
    cand = os.path.join(base, "lfd-summation-systems", "ic_msum_accel")
    try:
        os.makedirs(cand, exist_ok=True)
        if os.access(cand, os.W_OK):
            return cand
    except OSError:
        pass
    fb = os.path.join(tempfile.gettempdir(), f"ic-msum-accel-{os.getuid()}")
    os.makedirs(fb, exist_ok=True)
    return fb


def _find_rustc() -> str | None:
    for cand in (
        os.environ.get("RUSTC"),
        shutil.which("rustc"),
        os.path.expanduser("~/.cargo/bin/rustc"),
    ):
        if cand and os.path.isfile(cand) and os.access(cand, os.X_OK):
            return cand
    return None


def _bind(lib: ctypes.CDLL) -> ctypes.CDLL:
    u64_p = ctypes.POINTER(ctypes.c_uint64)
    i64_p = ctypes.POINTER(ctypes.c_int64)
    u32_p = ctypes.POINTER(ctypes.c_uint32)

    lib.msum_det_prime.argtypes = [ctypes.c_uint64, ctypes.c_size_t, u64_p]
    lib.msum_det_prime.restype = ctypes.c_uint64

    lib.msum_det_bin.argtypes = [ctypes.c_uint32, u32_p, u32_p, ctypes.c_size_t, u32_p]
    lib.msum_det_bin.restype = ctypes.c_uint32

    lib.msum_sylvester_grid_prime.argtypes = [
        ctypes.c_uint64, ctypes.c_size_t, ctypes.c_size_t,
        ctypes.c_size_t, u64_p, ctypes.c_size_t, u64_p, i64_p,
    ]
    lib.msum_sylvester_grid_prime.restype = ctypes.c_int32

    lib.msum_sylvester_grid_bin.argtypes = [
        ctypes.c_uint32, u32_p, u32_p, ctypes.c_size_t, ctypes.c_size_t,
        ctypes.c_size_t, u32_p, ctypes.c_size_t, u32_p, u64_p,
    ]
    lib.msum_sylvester_grid_bin.restype = ctypes.c_int32

    lib.msum_binary_m3_truth.argtypes = [
        ctypes.c_uint32, u32_p, u32_p, ctypes.c_size_t, u32_p, ctypes.c_size_t, u32_p, u64_p,
    ]
    lib.msum_binary_m3_truth.restype = ctypes.c_int32
    return lib


def get_lib() -> ctypes.CDLL | None:
    global _LIB, _TRIED
    if os.environ.get("LFD_NO_MSUM_ACCEL") == "1":
        return None
    if _TRIED:
        return _LIB
    _TRIED = True
    if not os.path.isfile(_RUST_SRC):
        return None
    try:
        with open(_RUST_SRC, "rb") as fh:
            src_bytes = fh.read()
    except OSError:
        return None

    key = hashlib.sha256(src_bytes + f":{sys.platform}:{platform.machine()}".encode()).hexdigest()[:16]
    cdir = _cache_dir()
    lib_path = os.path.join(cdir, f"libic_msum_accel-{key}{_ext()}")
    if not os.path.isfile(lib_path):
        rustc = _find_rustc()
        if not rustc:
            return None
        lock_path = os.path.join(cdir, f"libic_msum_accel-{key}.lock")
        try:
            with open(lock_path, "a+", encoding="utf-8") as lfh:
                fcntl.flock(lfh, fcntl.LOCK_EX)
                if not os.path.isfile(lib_path):
                    tmp_out = f"{lib_path}.tmp.{os.getpid()}"
                    res = subprocess.run(
                        [
                            rustc, "--edition", "2021", "--crate-type", "cdylib",
                            "-C", "opt-level=3", "-C", "strip=debuginfo",
                            _RUST_SRC, "-o", tmp_out,
                        ],
                        capture_output=True, timeout=60, check=False,
                    )
                    if res.returncode != 0 or not os.path.isfile(tmp_out):
                        try:
                            os.unlink(tmp_out)
                        except OSError:
                            pass
                        return None
                    os.replace(tmp_out, lib_path)
        except (OSError, subprocess.SubprocessError):
            return None
    try:
        _LIB = _bind(ctypes.CDLL(lib_path))
    except OSError:
        _LIB = None
    return _LIB


def sylvester_grid_prime(p: int, df: int, dg: int, f_highs: list[list[int]], g_highs: list[list[int]]) -> np.ndarray | None:
    if p <= 1 or p >= (1 << 63):
        return None
    lib = get_lib()
    if lib is None:
        return None
    n_pref = len(f_highs)
    n_suff = len(g_highs)
    f_arr = np.ascontiguousarray(f_highs, dtype=np.uint64)
    g_arr = np.ascontiguousarray(g_highs, dtype=np.uint64)
    out = np.empty((n_pref, n_suff), dtype=np.int64)
    rc = lib.msum_sylvester_grid_prime(
        p, df, dg, n_pref,
        f_arr.ctypes.data_as(ctypes.POINTER(ctypes.c_uint64)),
        n_suff,
        g_arr.ctypes.data_as(ctypes.POINTER(ctypes.c_uint64)),
        out.ctypes.data_as(ctypes.POINTER(ctypes.c_int64)),
    )
    return out if rc == 0 else None


def sylvester_grid_bin(
    order: int, exp_arr: np.ndarray, log_arr: np.ndarray,
    df: int, dg: int, f_highs: list[list[int]], g_highs: list[list[int]],
) -> np.ndarray | None:
    lib = get_lib()
    if lib is None:
        return None
    n_pref = len(f_highs)
    n_suff = len(g_highs)
    f_arr = np.ascontiguousarray(f_highs, dtype=np.uint32)
    g_arr = np.ascontiguousarray(g_highs, dtype=np.uint32)
    out = np.empty(n_pref * n_suff, dtype=np.uint64)
    rc = lib.msum_sylvester_grid_bin(
        order,
        exp_arr.ctypes.data_as(ctypes.POINTER(ctypes.c_uint32)),
        log_arr.ctypes.data_as(ctypes.POINTER(ctypes.c_uint32)),
        df, dg, n_pref,
        f_arr.ctypes.data_as(ctypes.POINTER(ctypes.c_uint32)),
        n_suff,
        g_arr.ctypes.data_as(ctypes.POINTER(ctypes.c_uint32)),
        out.ctypes.data_as(ctypes.POINTER(ctypes.c_uint64)),
    )
    return out if rc == 0 else None


def binary_m3_truth(
    order: int, exp_arr: np.ndarray, log_arr: np.ndarray,
    abc1: list[tuple[int, int, int]], abc2: list[tuple[int, int, int]],
) -> np.ndarray | None:
    lib = get_lib()
    if lib is None:
        return None
    n_pref = len(abc1)
    n_suff = len(abc2)
    a1 = np.ascontiguousarray(abc1, dtype=np.uint32)
    a2 = np.ascontiguousarray(abc2, dtype=np.uint32)
    out = np.empty(n_pref * n_suff, dtype=np.uint64)
    rc = lib.msum_binary_m3_truth(
        order,
        exp_arr.ctypes.data_as(ctypes.POINTER(ctypes.c_uint32)),
        log_arr.ctypes.data_as(ctypes.POINTER(ctypes.c_uint32)),
        n_pref, a1.ctypes.data_as(ctypes.POINTER(ctypes.c_uint32)),
        n_suff, a2.ctypes.data_as(ctypes.POINTER(ctypes.c_uint32)),
        out.ctypes.data_as(ctypes.POINTER(ctypes.c_uint64)),
    )
    return out if rc == 0 else None
