"""Bảng census cho abstract arXiv:2612.44811 (chạy từ gốc repo)."""
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from qcoherent_lab import (  # noqa: E402
    concurrence_toy, contrast_toy, g1_toy, g_distance_from, g_interval,
    g_relative_error, s_excess_in_quoted_errors, s_interval,
    suppression_factor, tsirelson_bound, violation_fraction, visibility_toy,
)


def main():
    lo, hi = g_interval()
    print("== g_cross^(2)(0) = 0,080 ± 0,004 ==")
    print(f"khoảng ±1 sai số trích: [{float(lo):.3f}; {float(hi):.3f}]")
    print(f"sai số tương đối: {float(g_relative_error()) * 100:.1f}%")
    print(f"cách mức không tương quan g=1: {g_distance_from(1)} sai số trích")
    print(f"cách 0: {g_distance_from(0)} sai số trích")
    print(f"nén trùng hợp chéo 1/g: {float(suppression_factor()):.2f}x "
          f"[{float(suppression_factor(hi)):.2f}; {float(suppression_factor(lo)):.2f}]")
    print("\n== Đồ chơi tương phản cổng đơn / chéo (autocorrelation giả định) ==")
    for auto in (Fraction(9, 10), Fraction(95, 100), Fraction(99, 100), Fraction(1)):
        print(f"auto={float(auto):.2f}: {float(contrast_toy(auto)):.3f}x")
    slo, shi = s_interval()
    print("\n== S (CHSH postselected) = 2,54 ± 0,05, dự đoán 2,54 ==")
    print(f"khoảng: [{float(slo):.2f}; {float(shi):.2f}], "
          f"vượt cổ điển 2 đúng {float(s_excess_in_quoted_errors()):.1f} sai số trích")
    print(f"Tsirelson 2√2 = {tsirelson_bound():.4f}; "
          f"S đạt {violation_fraction() * 100:.2f}% quãng vi phạm tối đa")
    print("\n== Đồ chơi nghịch đảo (abstract không nêu các số này) ==")
    for s in (2.49, 2.54, 2.59):
        print(f"S={s:.2f}: V={visibility_toy(s):.4f} "
              f"C={concurrence_toy(s):.4f} |g1|={g1_toy(s):.4f}")


if __name__ == "__main__":
    main()
