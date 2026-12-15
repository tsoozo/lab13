"""
Лаб 13 — хамралт (line/branch 100%) барьдаггүй цоорхойн НЭМЭЛТ тестүүд.

Хамралт зөвхөн "мөр/салаа ажилласан эсэх"-ийг хэмждэг. Харин дараахыг хэмждэггүй:
  1. NaN / inf — бүх харьцуулалт False болдог тул ямар ч салаа шинээр нээгдэхгүйгээр
     буруу утга "чимээгүй" өнгөрнө.
  2. Float-ийн хилийн хамгийн ойрын утга (40.000001, math.nextafter) — салаа аль
     хэдийн хамрагдсан ч хилийн нөхцөл (> эсвэл >=, 40 эсвэл 50) буруу байж болно.
  3. Тооны төрлүүд (int, float, Decimal, Fraction) ба тоо биш оролт.
  4. Инвариант (total_score үргэлж 0–100, нийлбэртэй тэнцүү) — оролтын бүх
     хилийн хослол дээр.
  5. Функцүүдийн хослол: gpa() -> scholarship() float нарийвчлал.

Ажиллуулах:  pytest -v test_calc_gaps.py
"""
import itertools
import math
from decimal import Decimal
from fractions import Fraction

import pytest

from calc import gpa, letter_grade, scholarship, total_score

XF = pytest.mark.xfail(strict=True, reason="calc.py лабыг >50 гэж шалгадаг, спект 0-40")

NAN = float("nan")
INF = float("inf")
EPS = 1e-6

MAX = {"att": 10, "lab": 40, "quiz1": 10, "quiz2": 10, "exam": 30}
NAMES = list(MAX)


def _args(**over):
    base = {k: 0 for k in NAMES}
    base.update(over)
    return [base[k] for k in NAMES]


def up(x):
    """x-ээс их хамгийн ойрын float."""
    return math.nextafter(x, INF)


def down(x):
    """x-ээс бага хамгийн ойрын float."""
    return math.nextafter(x, -INF)


# ===========================================================================
# 1. NaN ба хязгааргүй утга — спец: мужаас гадуур бол ValueError
# ===========================================================================
class TestNaNAndInfinity:
    @pytest.mark.parametrize("bad", [INF, -INF])
    def test_letter_grade_rejects(self, bad):
        with pytest.raises(ValueError):
            letter_grade(bad)

    @pytest.mark.parametrize("bad", [INF, -INF])
    def test_gpa_rejects_bad_score_in_list(self, bad):
        with pytest.raises(ValueError):
            gpa([90, bad, 80])

    @pytest.mark.parametrize("bad", [INF, -INF])
    def test_scholarship_rejects_bad_gpa(self, bad):
        with pytest.raises(ValueError):
            scholarship(bad, 15, False)

    @pytest.mark.parametrize("bad", [-INF])
    def test_scholarship_rejects_bad_credits(self, bad):
        with pytest.raises(ValueError):
            scholarship(3.5, bad, False)

    @pytest.mark.parametrize("name", NAMES)
    @pytest.mark.parametrize("bad", [INF, -INF])
    def test_total_score_rejects(self, name, bad):
        with pytest.raises(ValueError):
            total_score(*_args(**{name: bad}))


# ===========================================================================
# 2. Float-ийн хилийн хамгийн ойрын утга
# ===========================================================================
class TestFloatBoundaries:
    # letter_grade: зэрэглэлийн хил бүрийн яг доор/дээр
    @pytest.mark.parametrize(
        "edge, below, at",
        [(60, "F", "D"), (70, "D", "C"), (80, "C", "B"), (90, "B", "A")],
    )
    def test_letter_grade_tightest_edges(self, edge, below, at):
        assert letter_grade(down(edge)) == below
        assert letter_grade(edge - EPS) == below
        assert letter_grade(edge) == at
        assert letter_grade(up(edge)) == at

    @pytest.mark.parametrize("x", [down(0.0), -EPS, up(100.0), 100 + EPS])
    def test_letter_grade_outer_edges_raise(self, x):
        with pytest.raises(ValueError):
            letter_grade(x)

    def test_letter_grade_outer_edges_ok(self):
        assert letter_grade(0.0) == "F"
        assert letter_grade(-0.0) == "F"          # сөрөг тэг нь 0-тэй тэнцүү
        assert letter_grade(down(100.0)) == "A"

    # scholarship: голчийн хил
    @pytest.mark.parametrize(
        "g, credits, expected",
        [
            (down(3.8), 15, 70),
            (up(3.8), 15, 100),
            (down(3.4), 12, 50),
            (up(3.4), 12, 70),
            (down(3.0), 0, 0),
            (up(3.0), 0, 50),
        ],
    )
    def test_scholarship_gpa_tightest_edges(self, g, credits, expected):
        assert scholarship(g, credits, False) == expected

    @pytest.mark.parametrize(
        "credits, expected", [(14.999999, 70), (15.0, 100), (11.999999, 50), (12.0, 70)]
    )
    def test_scholarship_credit_float_edges(self, credits, expected):
        assert scholarship(3.9, credits, False) == expected

    @pytest.mark.parametrize("g, credits", [(up(4.0), 15), (down(0.0), 15), (3.5, down(0.0))])
    def test_scholarship_outer_edges_raise(self, g, credits):
        with pytest.raises(ValueError):
            scholarship(g, credits, False)

    # total_score: компонент бүрийн дээд хилийн хамгийн ойрын утга
    @pytest.mark.parametrize("name", [pytest.param(n, marks=XF) if n == "lab" else n for n in NAMES])
    def test_total_score_just_above_max_raises(self, name):
        for x in (up(float(MAX[name])), MAX[name] + EPS):   # жишээ нь 40.000001
            with pytest.raises(ValueError):
                total_score(*_args(**{name: x}))

    @pytest.mark.parametrize("name", NAMES)
    def test_total_score_just_below_max_ok(self, name):
        x = down(float(MAX[name]))
        assert total_score(*_args(**{name: x})) == pytest.approx(x)

    @pytest.mark.parametrize("name", NAMES)
    def test_total_score_just_below_zero_raises(self, name):
        with pytest.raises(ValueError):
            total_score(*_args(**{name: down(0.0)}))


# ===========================================================================
# 3. Тооны төрлүүд: int, float, Decimal, Fraction — ижил үр дүн
# ===========================================================================
NUMERIC_TYPES = [int, float, Decimal, Fraction]


class TestNumericTypes:
    @pytest.mark.parametrize("t", NUMERIC_TYPES)
    @pytest.mark.parametrize(
        "score, expected", [(0, "F"), (59, "F"), (60, "D"), (80, "B"), (90, "A"), (100, "A")]
    )
    def test_letter_grade_same_for_all_types(self, t, score, expected):
        assert letter_grade(t(score)) == expected

    def test_letter_grade_exact_fractional_types(self):
        assert letter_grade(Decimal("89.99")) == "B"
        assert letter_grade(Decimal("90.00")) == "A"
        assert letter_grade(Fraction(5999, 100)) == "F"   # 59.99
        assert letter_grade(Fraction(181, 2)) == "A"      # 90.5

    @pytest.mark.parametrize("t", NUMERIC_TYPES)
    def test_letter_grade_out_of_range_all_types(self, t):
        for v in (-1, 101):
            with pytest.raises(ValueError):
                letter_grade(t(v))

    def test_int_and_float_equal(self):
        for s in range(0, 101):
            assert letter_grade(s) == letter_grade(float(s))

    @XF
    @pytest.mark.parametrize("t", NUMERIC_TYPES)
    def test_total_score_types(self, t):
        assert total_score(*(t(v) for v in (10, 40, 10, 10, 30))) == 100
        with pytest.raises(ValueError):
            total_score(t(10), t(41), t(10), t(10), t(30))

    @pytest.mark.parametrize(
        "g", [4, 3.8, Decimal("3.8"), Fraction(19, 5)], ids=["int", "float", "Decimal", "Fraction"]
    )
    def test_scholarship_types(self, g):
        assert scholarship(g, 15, False) == 100
        assert scholarship(g, 14, False) == 70

    def test_gpa_accepts_mixed_types(self):
        assert gpa([90, 80.0, Decimal("70"), Fraction(60)]) == pytest.approx(2.5)

    @pytest.mark.parametrize("bad", ["90", None, [90], object()])
    def test_non_numeric_rejected(self, bad):
        """Спец төрлийн талаар хэлээгүй ч тоо биш оролт ЧИМЭЭГҮЙ хүлээн авагдах ёсгүй."""
        with pytest.raises((TypeError, ValueError)):
            letter_grade(bad)
        with pytest.raises((TypeError, ValueError)):
            total_score(bad, 0, 0, 0, 0)


# ===========================================================================
# 4. total_score инвариант: үр дүн ҮРГЭЛЖ 0–100 ба нийлбэртэй тэнцүү
#    Компонент бүрийн хилийн утгуудын бүх хослол (7^5 = 16807 тохиолдол)
# ===========================================================================
def _edge_values(mx):
    return [down(0.0), 0, EPS, mx / 2, mx - EPS, mx, mx + EPS]


ALL_COMBOS = list(itertools.product(*(_edge_values(MAX[k]) for k in NAMES)))


class TestTotalScoreInvariant:
    @XF
    def test_invariant_on_all_boundary_combinations(self):
        violations = []
        for vals in ALL_COMBOS:
            valid = all(0 <= v <= MAX[k] for v, k in zip(vals, NAMES))
            try:
                r = total_score(*vals)
            except ValueError:
                if valid:
                    violations.append(("хүчинтэй оролтыг татгалзсан", vals))
                continue
            if not valid:
                violations.append(("хүчингүй оролтыг хүлээн авсан", vals, r))
            elif not (0 <= r <= 100):
                violations.append(("0–100-аас гадуур", vals, r))
            elif r != pytest.approx(sum(vals)):
                violations.append(("нийлбэр биш", vals, r))
        assert not violations, f"{len(violations)} зөрчил, эхний 5: {violations[:5]}"

    @pytest.mark.parametrize("lab", [40, up(40.0)] + [pytest.param(v, marks=XF) for v in (40.000001, 40.5, 45, 49.999, 50)])
    def test_max_other_components_never_exceed_100(self, lab):
        """Бусад компонент дээд утгатай үед лаб ямар ч утгатай байсан 100-аас хэтрэхгүй."""
        try:
            r = total_score(10, lab, 10, 10, 30)
        except ValueError:
            return
        assert r <= 100, f"lab={lab} -> {r} (> 100)"

    def test_monotonic_in_each_component(self):
        """Нэг компонентыг өсгөхөд нийт оноо буурахгүй."""
        for name in NAMES:
            prev = -1
            for i in range(0, MAX[name] * 4 + 1):
                v = i / 4
                r = total_score(*_args(**{name: v}))
                assert r >= prev
                prev = r

    def test_float_sum_at_max_is_not_above_100(self):
        """Float нэмэх алдаа (0.1+0.2 маягийн) дээд хил дээр 100-аас хэтрүүлэх ёсгүй."""
        assert total_score(0.1, 39.9, 9.9, 9.9, 30.0) <= 100
        assert total_score(9.9, 39.9, 9.9, 9.9, 30.0) <= 100
        assert total_score(10.0, 40.0, 10.0, 10.0, 30.0) <= 100


# ===========================================================================
# 5. Хослол: gpa() -> scholarship() — бутархай голч хилтэй яг тэнцэх
# ===========================================================================
class TestGpaScholarshipIntegration:
    @pytest.mark.parametrize(
        "scores, credits, expected",
        [
            ([95, 95, 95, 95, 85], 15, 100),   # 19/5 = 3.8 яг
            ([95, 95, 95, 95, 85], 14, 70),
            ([95, 95, 85, 85, 85], 12, 70),    # 17/5 = 3.4 яг
            ([95, 95, 85, 85, 85], 11, 50),
            ([85, 85, 85], 0, 50),              # 3.0 яг
            ([85, 85, 75], 30, 0),              # 8/3 ≈ 2.67
            ([95, 95, 95, 95, 95, 95, 95, 95, 95, 75], 15, 100),  # 38/10 = 3.8
        ],
    )
    def test_gpa_feeds_scholarship_exact_edges(self, scores, credits, expected):
        assert scholarship(gpa(scores), credits, False) == expected

    def test_gpa_repeating_fraction(self):
        g = gpa([90, 80, 80])          # 10/3
        assert g == pytest.approx(10 / 3)
        assert 0 <= g <= 4
        assert scholarship(g, 12, False) == 50
