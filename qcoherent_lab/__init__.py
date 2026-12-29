"""Kiểm chứng số học chính xác (Fraction) cho trường quasi-coherent vướng víu.

Nguồn duy nhất: abstract arXiv:2612.44811 (Wang, Zeng, Xiu-Bin Liu, Wu,
Li Liu, Hanqing Liu, Ni, Niu, Yuan; nộp 28/12/2026). Không tái lập thí
nghiệm/mô hình gốc; chỉ suy ra hệ quả số học từ hai số abstract công bố:
g_cross^(2)(0) = 0,080 ± 0,004 và S (CHSH, postselected) = 2,54 ± 0,05,
khớp giá trị dự đoán 2,54 từ đo coherence độc lập. Mô hình abstract nêu:
concurrence của cặp photon postselected bằng |g^(1)(delay)|^2, nhưng
abstract không cho giá trị g^(1), delay, concurrence, tỉ lệ postselection,
autocorrelation từng cổng (chỉ "near-unity"), count rate hay thời gian
coherence. Mọi nghịch đảo concurrence/visibility dưới đây là đồ chơi có
nhãn rõ, không phải số của bài báo.
"""
from fractions import Fraction
import math

G_CROSS = Fraction(80, 1000)
G_CROSS_ERR = Fraction(4, 1000)
S_CHSH = Fraction(254, 100)
S_ERR = Fraction(5, 100)
S_PREDICTED = Fraction(254, 100)
CLASSICAL_BOUND = Fraction(2, 1)


def g_interval():
    return (G_CROSS - G_CROSS_ERR, G_CROSS + G_CROSS_ERR)


def g_relative_error():
    return G_CROSS_ERR / G_CROSS


def g_distance_from(value):
    """Khoảng cách tới `value` theo đơn vị sai số đã trích (Fraction)."""
    return abs(Fraction(value) - G_CROSS) / G_CROSS_ERR


def suppression_factor(g=G_CROSS):
    """1/g: hệ số nén trùng hợp chéo so với mức không tương quan g=1."""
    return Fraction(1, 1) / Fraction(g)


def contrast_toy(auto):
    """Đồ chơi: tỉ lệ autocorrelation cổng đơn / g_cross, auto giả định."""
    return Fraction(auto) / G_CROSS


def s_interval():
    return (S_CHSH - S_ERR, S_CHSH + S_ERR)


def s_excess_over_classical():
    return S_CHSH - CLASSICAL_BOUND


def s_excess_in_quoted_errors():
    return s_excess_over_classical() / S_ERR


def tsirelson_bound():
    return 2.0 * math.sqrt(2.0)


def s_fraction_of_tsirelson(s=2.54):
    return s / tsirelson_bound()


def violation_fraction(s=2.54):
    """Phần quãng cổ điển 2 -> Tsirelson 2√2 mà S đã đi được."""
    return (s - 2.0) / (tsirelson_bound() - 2.0)


def visibility_toy(s=2.54):
    """Đồ chơi Franson: nếu S = 2√2·V thì V = S/(2√2). Abstract không nêu V."""
    return s / tsirelson_bound()


def concurrence_toy(s=2.54):
    """Đồ chơi hai qubit thuần: nếu S = 2√(1+C²) thì C = √((S/2)²−1).

    Abstract chỉ nêu C = |g^(1)(delay)|², không nêu quan hệ S–C, độ thuần
    trạng thái hay tỉ lệ postselection; đây là nghịch đảo minh họa.
    """
    if s < 2.0:
        raise ValueError("S < 2 không nghịch đảo được theo công thức đồ chơi")
    return math.sqrt((s / 2.0) ** 2 - 1.0)


def g1_toy(s=2.54):
    """Đồ chơi: |g^(1)| = √C với C từ concurrence_toy."""
    return math.sqrt(concurrence_toy(s))


def rounding_interval(value, decimals):
    """Khoảng giá trị thật tương thích với số đã làm tròn (Fraction)."""
    half = Fraction(1, 2 * 10 ** decimals)
    v = Fraction(value)
    return (v - half, v + half)


def max_true_prediction_gap():
    """Chênh lệch thật tối đa giữa S đo và S dự đoán cùng hiện 2,54.

    Cả hai nằm trong [2,535; 2,545) nên chênh < 0,01 = 1/5 sai số trích.
    Sai số của dự đoán không được abstract nêu.
    """
    lo, hi = rounding_interval(S_CHSH, 2)
    return hi - lo
