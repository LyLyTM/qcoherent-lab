import unittest
from fractions import Fraction

from qcoherent_lab import (
    G_CROSS, S_CHSH, S_PREDICTED, concurrence_toy, contrast_toy, g1_toy,
    g_distance_from, g_interval, g_relative_error, max_true_prediction_gap,
    rounding_interval, s_excess_in_quoted_errors, s_excess_over_classical,
    s_fraction_of_tsirelson, s_interval, suppression_factor,
    tsirelson_bound, violation_fraction, visibility_toy,
)


class TestGCross(unittest.TestCase):
    def test_interval(self):
        self.assertEqual(g_interval(), (Fraction(19, 250), Fraction(21, 250)))

    def test_relative_error_five_percent(self):
        self.assertEqual(g_relative_error(), Fraction(1, 20))

    def test_distance_from_uncorrelated(self):
        self.assertEqual(g_distance_from(1), Fraction(230))

    def test_distance_from_zero(self):
        self.assertEqual(g_distance_from(0), Fraction(20))

    def test_suppression(self):
        self.assertEqual(suppression_factor(), Fraction(25, 2))
        lo, hi = g_interval()
        self.assertEqual(suppression_factor(hi), Fraction(250, 21))
        self.assertEqual(suppression_factor(lo), Fraction(250, 19))

    def test_contrast_toy(self):
        self.assertEqual(contrast_toy(1), Fraction(25, 2))
        self.assertEqual(contrast_toy(Fraction(9, 10)), Fraction(45, 4))


class TestCHSH(unittest.TestCase):
    def test_interval_above_classical(self):
        self.assertEqual(s_interval(), (Fraction(249, 100), Fraction(259, 100)))
        self.assertGreater(s_interval()[0], 2)

    def test_excess(self):
        self.assertEqual(s_excess_over_classical(), Fraction(27, 50))
        self.assertEqual(s_excess_in_quoted_errors(), Fraction(54, 5))

    def test_predicted_matches_central(self):
        self.assertEqual(S_CHSH, S_PREDICTED)

    def test_tsirelson(self):
        self.assertAlmostEqual(tsirelson_bound(), 2.8284271247461903)
        self.assertAlmostEqual(s_fraction_of_tsirelson(), 0.8980256121, places=9)
        self.assertAlmostEqual(violation_fraction(), 0.6518376618, places=9)

    def test_visibility_toy(self):
        self.assertAlmostEqual(visibility_toy(), 0.8980256121, places=9)
        self.assertAlmostEqual(visibility_toy(2.49), 0.8803479426, places=9)
        self.assertAlmostEqual(visibility_toy(2.59), 0.9157032816, places=9)


class TestToyInversions(unittest.TestCase):
    def test_concurrence_toy(self):
        self.assertAlmostEqual(concurrence_toy(2.54), 0.7828793010, places=9)
        self.assertAlmostEqual(concurrence_toy(2.49), 0.7416367035, places=9)
        self.assertAlmostEqual(concurrence_toy(2.59), 0.8228152891, places=9)

    def test_g1_toy(self):
        self.assertAlmostEqual(g1_toy(2.54), 0.8848046683, places=9)
        self.assertAlmostEqual(g1_toy(2.54) ** 2, concurrence_toy(2.54), places=12)

    def test_concurrence_below_classical_raises(self):
        with self.assertRaises(ValueError):
            concurrence_toy(1.9)


class TestRounding(unittest.TestCase):
    def test_s_rounding_interval(self):
        self.assertEqual(rounding_interval(S_CHSH, 2),
                         (Fraction(507, 200), Fraction(509, 200)))

    def test_g_rounding_interval(self):
        self.assertEqual(rounding_interval(G_CROSS, 3),
                         (Fraction(159, 2000), Fraction(161, 2000)))

    def test_max_gap_one_fifth_quoted_error(self):
        self.assertEqual(max_true_prediction_gap(), Fraction(1, 100))


if __name__ == "__main__":
    unittest.main()
