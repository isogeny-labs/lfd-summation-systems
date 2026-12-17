"""Negative controls for the standalone witness checker."""

import tempfile
import unittest
from pathlib import Path

import numpy as np

from verify_witnesses import coefficients, read_witnesses, root, verify


class Controls(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tensor = coefficients(97, 25, 15, 34)
        cls.first, cls.second = read_witnesses(root / "witnesses/97-25-15-34.csv", 97)

    def test_both_certificates(self):
        verify(self.tensor, 97, self.first, 0)
        verify(self.tensor, 97, self.second, 1)

    def test_corrupt_constant_shift(self):
        corrupt = list(self.first)
        i, j, k, c = corrupt[0]
        self.assertEqual((i, j, k), (0, 0, 0))
        corrupt[0] = (0, 0, 0, (c + 1) % 97)
        with self.assertRaisesRegex(ValueError, "high term"):
            verify(self.tensor, 97, corrupt, 0)

    def test_wrong_selector(self):
        with self.assertRaisesRegex(ValueError, "projection"):
            verify(self.tensor, 97, self.second, 0)

    def test_reverse_orientation(self):
        swapped = [(j, i, k, c) for i, j, k, c in self.first]
        with self.assertRaisesRegex(ValueError, "projection"):
            verify(self.tensor, 97, swapped, 0)

    def test_asymmetric_leakage(self):
        # Off-diagonal U,V in the order omitted by the generator.
        data = np.zeros((17,) * 5, dtype=np.int64)
        data[15, 15, 15, 15, 7] = 1
        with self.assertRaisesRegex(ValueError, "high term"):
            verify(data, 97, [(0, 0, 0, 1)], 0)

    def test_invalid_entries(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "bad.csv"
            for rows in ("0,1,0\n0,1,2", "3375,0,1", "1,0,97", "0,-1,2", "1,0,0"):
                path.write_text("index,first,second\n" + rows + "\n")
                with self.subTest(rows=rows), self.assertRaises(ValueError):
                    read_witnesses(path, 97)


if __name__ == "__main__":
    unittest.main()
