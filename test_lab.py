import math
import unittest
from lab import lab11


def same(value, expected):
    if isinstance(expected, (float, int)):
        if not math.isclose(value, expected, rel_tol=1e-9, abs_tol=1e-10):
            raise AssertionError(f"Observed {value}, expected {expected}")
    else:
        for x, y in zip(value, expected, strict=True):
            same(x, y)


class Chapter11(unittest.TestCase):
    def test_experiment(self):
        r = lab11(None)
        same(r['discrepancy'], 0)
        same(r['projected'], [.5, -.5])
        same(r['unedited_bias'], [1, 0])


if __name__ == "__main__":
    unittest.main()
