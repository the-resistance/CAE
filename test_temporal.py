import unittest
from datetime import date
from temporal import analyze

def row(day, score, weight=1, domain="western"):
    return dict(date=day, archetype="Virgo", category="romantic",
                domain=domain, score=score, weight=weight)

class TemporalTests(unittest.TestCase):
    def test_weighted(self):
        r=analyze([row("2026-01-01",1,3),row("2026-01-01",-1,1,"vedic")])[0]
        self.assertAlmostEqual(r["mean"],0.5)
        self.assertEqual(len(r["quartiles"]), 3)
        for q in r["quartiles"]:
            self.assertAlmostEqual(q, 0.5, delta=1e-12)
    def test_distribution(self):
        r=analyze([row("2026-01-01",1),row("2026-01-02",1),row("2026-01-04",-1)],start=date(2025,12,31),end=date(2026,1,5))[0]
        self.assertAlmostEqual(r["mean"],1/3)
        self.assertAlmostEqual(r["variance"],8/9)
        self.assertAlmostEqual(r["favorable_fraction"],2/3)
        self.assertEqual(r["longest_favorable_streak"],2)
        self.assertEqual(r["missing_days"],3)
    def test_invalid(self):
        for score in [2,float("nan"),float("inf")]:
            with self.assertRaises(ValueError):
                analyze([row("2026-01-01",score)])
        with self.assertRaises(ValueError):
            analyze([row("2026-01-01",1,-1)])
        with self.assertRaises(ValueError):
            analyze([row("2026-01-01",1)]*2)
    def test_zero_weight(self):
        self.assertEqual(analyze([row("2026-01-01",1,0)]),[])
    def test_large_weights(self):
        self.assertEqual(analyze([row("2026-01-01",1,1e308),row("2026-01-01",-1,1e308,"vedic")])[0]["mean"],0)

if __name__ == "__main__":
    unittest.main()
