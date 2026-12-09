
import math
import pytest
import calc

BUG = pytest.mark.xfail(strict=True, reason="Нуугдсан алдаа: calc.py lab > 50 (спец: 40)")


# ==========================================
# 1. FLOATING-POINT BOUNDARIES
# ==========================================

@pytest.mark.parametrize(
    "score, expected",
    [
        (89.999999, "B"),
        (90.000001, "A"),
        (79.999999, "C"),
        (80.000001, "B"),
        (69.999999, "D"),
        (70.000001, "C"),
        (59.999999, "F"),
        (60.000001, "D"),
        (99.999999, "A"),
        (0.000001, "F"),
    ],
)
def test_letter_grade_float_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize(
    "score",
    [
        math.nextafter(0.0, -math.inf),
        math.nextafter(100.0, math.inf),
    ],
)
def test_letter_grade_immediately_outside_range(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# ==========================================
# 2. BOOL INPUTS
# Python bool is a subclass of int
# ==========================================

@pytest.mark.parametrize(
    "score, expected",
    [
        (True, "F"),
        (False, "F"),
    ],
)
def test_letter_grade_boolean(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize(
    "gpa_val, credits, expected",
    [
        # ЗАСВАР (hallucination): AI буруу тооцоолсон хүлээгдэх утгууд
        # (True, 15, 50)  -> True==1 тул gpa=1 -> 0
        # (3.8, True, 0)  -> credits=1, gpa>=3.0 -> 50
        # (3.8, False, 70)-> credits=0, gpa>=3.0 -> 50
        (True, 15, 0),
        (False, 15, 0),
        (3.8, True, 50),
        (3.8, False, 50),
    ],
)
def test_scholarship_boolean_inputs(gpa_val, credits, expected):
    assert calc.scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize(
    "args, expected",
    [
        ((True, 10, 10, 10, 30), 61),
        ((False, 10, 10, 10, 30), 60),
        ((10, True, 10, 10, 30), 61),
        ((10, 10, True, 10, 30), 61),
        ((10, 10, 10, False, 30), 60),
        ((10, 10, 10, 10, True), 41),
    ],
)
def test_total_score_boolean_inputs(args, expected):
    assert calc.total_score(*args) == expected


# ==========================================
# 3. NONE INPUTS
# ==========================================

@pytest.mark.parametrize(
    "score",
    [None],
)
def test_letter_grade_none(score):
    with pytest.raises(TypeError):
        calc.letter_grade(score)


@pytest.mark.parametrize(
    "scores",
    [
        [None],
        [90, None],
    ],
)
def test_gpa_none_in_list(scores):
    with pytest.raises(TypeError):
        calc.gpa(scores)


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (None, 15),
        (3.8, None),
        (None, None),
    ],
)
def test_scholarship_none_inputs(gpa_val, credits):
    with pytest.raises(TypeError):
        calc.scholarship(gpa_val, credits, False)


@pytest.mark.parametrize(
    "args",
    [
        (None, 20, 5, 5, 15),
        (10, None, 5, 5, 15),
        (10, 20, None, 5, 15),
        (10, 20, 5, None, 15),
        (10, 20, 5, 5, None),
    ],
)
def test_total_score_none_inputs(args):
    with pytest.raises(TypeError):
        calc.total_score(*args)


# ==========================================
# 4. NaN AND INFINITY
# ==========================================

@pytest.mark.parametrize(
    "score",
    # ХАССАН (спецд тодорхойгүй): float("nan") — NaN-ийн тухай спецификацид заагаагүй
    [float("inf"), float("-inf")],
)
def test_letter_grade_non_finite_values(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# ХАССАН (спецд тодорхойгүй): test_gpa_nan — NaN-д ValueError гэж спецд заагаагүй


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        # ХАССАН: (nan, 15), (3.8, nan) — спецд NaN заагаагүй (тодорхойгүй);
        #   (3.8, inf) — hallucination: спец "credits 0+" тул inf хүчинтэй оролт
        (float("inf"), 15),
        (float("-inf"), 15),
    ],
)
def test_scholarship_non_finite_values(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


@pytest.mark.parametrize(
    "args",
    [
        # ХАССАН (спецд тодорхойгүй): NaN-тай 3 тохиолдол
        (10, 10, float("inf"), 5, 15),
        (10, 10, 5, float("-inf"), 15),
    ],
)
def test_total_score_non_finite_values(args):
    with pytest.raises(ValueError):
        calc.total_score(*args)


# ==========================================
# 5. STRING AND OTHER INVALID TYPES
# ==========================================

@pytest.mark.parametrize(
    "score",
    ["90", "", "A", "ninety"],
)
def test_letter_grade_string_input(score):
    with pytest.raises((TypeError, ValueError)):
        calc.letter_grade(score)


@pytest.mark.parametrize(
    "scores",
    [
        ["90"],
        ["A"],
        [90, "80"],
    ],
)
def test_gpa_string_inputs(scores):
    with pytest.raises((TypeError, ValueError)):
        calc.gpa(scores)


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        ("3.8", 15),
        (3.8, "15"),
        ("invalid", "invalid"),
    ],
)
def test_scholarship_string_inputs(gpa_val, credits):
    with pytest.raises((TypeError, ValueError)):
        calc.scholarship(gpa_val, credits, False)


@pytest.mark.parametrize(
    "args",
    [
        ("10", 20, 5, 5, 15),
        (10, "20", 5, 5, 15),
        (10, 20, "5", 5, 15),
        (10, 20, 5, "5", 15),
        (10, 20, 5, 5, "15"),
    ],
)
def test_total_score_string_inputs(args):
    with pytest.raises((TypeError, ValueError)):
        calc.total_score(*args)


# ==========================================
# 6. SCHOLARSHIP VIOLATION FLAG
# ==========================================

@pytest.mark.parametrize(
    "violation, expected",
    [
        (True, 0),
        (False, 100),
        (1, 0),
        (0, 100),
    ],
)
def test_scholarship_violation_flag(violation, expected):
    assert calc.scholarship(4.0, 15, violation) == expected


# ==========================================
# 7. TOTAL SCORE SPECIFICATION VIOLATION
# ==========================================

@pytest.mark.parametrize(
    "args",
    [
        (10, 41, 10, 10, 30),
        (10, 50, 10, 10, 30),
    ],
)
@BUG  # Жинхэнэ алдаа олсон — xfail болгож баримтжуулсан
def test_lab_must_not_exceed_40(args):
    with pytest.raises(ValueError):
        calc.total_score(*args)


def test_total_score_upper_bound_with_valid_inputs():
    result = calc.total_score(10, 40, 10, 10, 30)
    assert 0 <= result <= 100


# ==========================================
# 8. NUMERIC TYPE COMPATIBILITY
# ==========================================

@pytest.mark.parametrize(
    "score, expected",
    [
        (90.0, "A"),
        (80.0, "B"),
        (70.0, "C"),
        (60.0, "D"),
        (0.0, "F"),
    ],
)
def test_integer_equivalent_floats(score, expected):
    assert calc.letter_grade(score) == expected


def test_gpa_with_mixed_integer_float_scores():
    assert calc.gpa([90, 80.0, 70, 60.0]) == pytest.approx(2.5)


# ==========================================
# 9. GPA MATHEMATICAL PROPERTIES
# ==========================================

def test_gpa_is_independent_of_score_order():
    first = calc.gpa([90, 80, 70, 60])
    second = calc.gpa([60, 70, 80, 90])
    assert first == second


def test_gpa_duplicate_scores():
    assert calc.gpa([90, 90, 90]) == 4.0


def test_gpa_always_between_zero_and_four():
    scores = [0, 25, 50, 75, 100]
    result = calc.gpa(scores)
    assert 0 <= result <= 4
