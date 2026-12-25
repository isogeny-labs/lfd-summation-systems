"""Offline transport guard; no network, installation, or solver execution."""
import hashlib
import unittest

CAP = 8_000_000

def verify(parts, size, digest, *, chunk_limit=4_000_000):
    """parts yields (status, content_range, content_encoding, bytes).

    Only under-cap whole archives are admitted. A future larger treatment
    requires separate authorization, not a change to chunk_limit.
    """
    if not 0 < size <= CAP or not 0 < chunk_limit <= CAP:
        raise ValueError("budget")
    h = hashlib.sha256()
    offset = 0
    for status, span, encoding, data in parts:
        if offset >= size:
            raise ValueError("extra response")
        length = min(chunk_limit, size - offset)
        expected = f"bytes {offset}-{offset + length - 1}/{size}"
        if status != 206 or span != expected or encoding not in (None, "identity"):
            raise ValueError("response metadata")
        if len(data) != length:
            raise ValueError("response length")
        h.update(data)
        offset += length
    if offset != size or h.hexdigest() != digest:
        raise ValueError("incomplete or wrong digest")
    return h.hexdigest()


class Controls(unittest.TestCase):
    def setUp(self):
        self.data = b"abcdefghij"
        self.digest = hashlib.sha256(self.data).hexdigest()
        self.parts = [(206, "bytes 0-3/10", None, b"abcd"),
                      (206, "bytes 4-7/10", "identity", b"efgh"),
                      (206, "bytes 8-9/10", None, b"ij")]

    def test_valid(self):
        self.assertEqual(verify(self.parts, 10, self.digest, chunk_limit=4), self.digest)

    def test_invalid(self):
        cases = [
            [(200, "bytes 0-3/10", None, b"abcd")] + self.parts[1:],
            [(206, "bytes 1-4/10", None, b"abcd")] + self.parts[1:],
            [(206, "bytes 0-3/11", None, b"abcd")] + self.parts[1:],
            [(206, "bytes 0-3/10", "gzip", b"abcd")] + self.parts[1:],
            [(206, "bytes 0-3/10", None, b"abc")] + self.parts[1:],
            [self.parts[0], self.parts[0], self.parts[2]],
            self.parts[::-1], self.parts[:-1], self.parts + [self.parts[-1]],
            self.parts[:-1] + [(206, "bytes 8-9/10", None, b"ix")],
        ]
        for i, parts in enumerate(cases):
            with self.subTest(i=i), self.assertRaises(ValueError):
                verify(parts, 10, self.digest, chunk_limit=4)

    def test_whole_archive_cap(self):
        for size in (14_540_104, 16_232_388):
            with self.subTest(size=size), self.assertRaisesRegex(ValueError, "budget"):
                verify([], size, self.digest, chunk_limit=4_000_000)


if __name__ == "__main__":
    unittest.main()
