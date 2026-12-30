import unittest
from itertools import product
from examples.qubo_basics import qubo, ising, solve


class QuboTests(unittest.TestCase):
    def test_equivalence(self):
        for bits in product((0, 1), repeat=3):
            with self.subTest(bits=bits):
                self.assertEqual(qubo(bits), ising(bits))

    def test_known_optimum(self):
        result = solve()
        self.assertEqual(len(result["states"]), 8)
        self.assertEqual(result["minimum_energy"], -7)
        self.assertEqual(result["maximum_cut_weight"], 7)
        self.assertEqual(result["optimal_bitstrings"], ["001", "110"])
