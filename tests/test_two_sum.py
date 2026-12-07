import runpy
import unittest
from pathlib import Path


class TwoSumTest(unittest.TestCase):
    def test_examples(self):
        path = Path(__file__).resolve().parents[1] / "arrays" / "0001-two-sum.py"
        solution = runpy.run_path(str(path))["Solution"]()
        for numbers, target, expected in (
            ([2, 7, 11, 15], 9, [0, 1]),
            ([3, 3], 6, [0, 1]),
            ([1, 2], 10, []),
        ):
            with self.subTest(numbers=numbers, target=target):
                self.assertEqual(solution.twoSum(numbers, target), expected)
