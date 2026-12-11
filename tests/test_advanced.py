import unittest
import numpy as np
from advanced import analyze, fit
from survey import CONSTRUCTS, ITEMS


class AdvancedTests(unittest.TestCase):
    def test_ols(self):
        x = np.arange(10, dtype=float)
        y = 2 + 3*x + np.array([1,-1,0,0,0,0,0,0,-1,1])
        result = fit(x[:,None], y)
        self.assertAlmostEqual(result['beta'][1], 3)
        self.assertGreater(result['r2'], .99)

    def test_rank_deficiency(self):
        x = np.arange(10, dtype=float)
        with self.assertRaises(ValueError):
            fit(np.column_stack([x,x]), x)

    def test_synthetic_analysis(self):
        rng = np.random.default_rng(17)
        records = []
        for _ in range(60):
            row = {}
            for k in CONSTRUCTS:
                values = rng.integers(1,6,5)
                row.update(zip(ITEMS[k], map(int,values)))
                row[k] = float(values.mean())
            records.append(row)
        result = analyze(records, draws=100)
        self.assertEqual(len(result['htmt']), 10)
        self.assertEqual(len(result['vif']), 4)
        self.assertEqual(len(result['indirect']), 3)
        self.assertGreaterEqual(result['bootstrap_valid'], 95)
        self.assertEqual(result, analyze(records, draws=100))

    def test_small_sample(self):
        with self.assertRaises(ValueError):
            analyze([{k:3 for k in CONSTRUCTS}]*5, draws=100)
