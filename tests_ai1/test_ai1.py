import math
import pytest
import calc


@pytest.mark.parametrize("score, expected", [
    (0, "F"), (0.01, "F"), (59.99, "F"), (60, "D"), (60.01, "D"), (69.99, "D"),
    (70, "C"), (70.01, "C"), (79.99, "C"), (80, "B"), (80.01, "B"), (89.99, "B"),
    (90, "A"), (90.01, "A"), (100, "A"), (50.5, "F"), (89.999, "B"),
])
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, 100.01, 101])
def test_letter_grade_out_of_range(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@pytest.mark.parametrize("score", [None, "90", "abc", [], {}])
def test_letter_grade_invalid_types(score):
    with pytest.raises((TypeError, ValueError)):
        calc.letter_grade(score)


@pytest.mark.parametrize("score", [float("nan"), float("inf"), -float("inf")])
def test_letter_grade_special_floats(score):
    if math.isnan(score):
        assert calc.letter_grade(score) == "F"
    else:
        with pytest.raises(ValueError):
            calc.letter_grade(score)


def test_letter_grade_bool():
    assert calc.letter_grade(False) == "F"
    assert calc.letter_grade(True) == "F"


@pytest.mark.parametrize("scores, expected", [
    ([90], 4.0), ([80], 3.0), ([70], 2.0), ([60], 1.0), ([0], 0.0),
    ([90, 80], 3.5), ([90, 80, 70, 60, 0], 2.0), ([100, 100], 4.0),
    ([0, 0], 0.0), ([89.99, 79.99, 69.99, 59.99], 1.5),
])
def test_gpa_valid_scores(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


@pytest.mark.parametrize("scores", [[], (), None])
def test_gpa_empty_or_invalid_collection(scores):
    with pytest.raises((ValueError, TypeError)):
        calc.gpa(scores)


@pytest.mark.parametrize("scores", [
    [-1], [101], [90, -1], [90, 101], [None], ["90"], ["A"],
    [float("inf")], [-float("inf")],
])
def test_gpa_invalid_scores(scores):
    with pytest.raises((ValueError, TypeError)):
        calc.gpa(scores)


def test_gpa_nan_score():
    assert calc.gpa([float("nan")]) == 0.0


def test_gpa_boolean_scores():
    assert calc.gpa([False, True]) == pytest.approx(0.0)


def test_gpa_result_range():
    assert 0 <= calc.gpa([100, 90, 80, 70, 60, 0]) <= 4


@pytest.mark.parametrize("gpa_val, credits, violation, expected", [
    (0, 0, False, 0), (2.99, 100, False, 0), (3.0, 0, False, 50),
    (3.0, 12, False, 50), (3.39, 15, False, 50), (3.4, 11, False, 50),
    (3.4, 12, False, 70), (3.79, 15, False, 70), (3.8, 14, False, 70),
    (3.8, 15, False, 100), (4.0, 100, False, 100), (4.0, 15, True, 0),
    (3.8, 15, True, 0), (0, 0, True, 0),
])
def test_scholarship_boundaries(gpa_val, credits, violation, expected):
    assert calc.scholarship(gpa_val, credits, violation) == expected


@pytest.mark.parametrize("gpa_val, credits", [
    (-0.01, 15), (4.01, 15), (-1, 0), (5, 20), (3.5, -1),
])
def test_scholarship_out_of_range(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


@pytest.mark.parametrize("gpa_val, credits", [
    (None, 15), (3.5, None), ("3.5", 15), (3.5, "15"),
    (float("inf"), 15), (-float("inf"), 15),
])
def test_scholarship_invalid_types(gpa_val, credits):
    with pytest.raises((TypeError, ValueError)):
        calc.scholarship(gpa_val, credits, False)


def test_scholarship_nan_gpa():
    assert calc.scholarship(float("nan"), 15, False) == 0


def test_scholarship_boolean_values():
    assert calc.scholarship(True, True, False) == 0


@pytest.mark.parametrize("gpa_val, credits, violation", [
    (0, 0, False), (3.0, 0, False), (3.4, 12, False),
    (3.8, 15, False), (4.0, 30, False), (4.0, 30, True),
])
def test_scholarship_return_range(gpa_val, credits, violation):
    assert calc.scholarship(gpa_val, credits, violation) in (0, 50, 70, 100)


@pytest.mark.parametrize("att, lab, quiz1, quiz2, exam, expected", [
    (0, 0, 0, 0, 0, 0), (10, 40, 10, 10, 30, 100), (0, 40, 0, 0, 0, 40),
    (10, 0, 0, 0, 0, 10), (0, 0, 10, 0, 0, 10), (0, 0, 0, 10, 0, 10),
    (0, 0, 0, 0, 30, 30), (5, 20, 5, 5, 15, 50),
    (9.99, 39.99, 9.99, 9.99, 29.99, 99.95),
])
def test_total_score_valid_values(att, lab, quiz1, quiz2, exam, expected):
    assert calc.total_score(att, lab, quiz1, quiz2, exam) == pytest.approx(expected)


@pytest.mark.parametrize("args", [
    (-0.01, 0, 0, 0, 0), (10.01, 0, 0, 0, 0), (0, -0.01, 0, 0, 0),
    pytest.param((0, 40.01, 0, 0, 0), marks=pytest.mark.xfail(strict=True, reason="calc.py лабыг >50 гэж шалгадаг, спект 0-40")),
    (0, 0, -0.01, 0, 0), (0, 0, 10.01, 0, 0), (0, 0, 0, -0.01, 0),
    (0, 0, 0, 10.01, 0), (0, 0, 0, 0, -0.01), (0, 0, 0, 0, 30.01),
])
def test_total_score_out_of_range(args):
    with pytest.raises(ValueError):
        calc.total_score(*args)


@pytest.mark.parametrize("args", [
    (None, 0, 0, 0, 0), (0, None, 0, 0, 0), (0, 0, None, 0, 0),
    (0, 0, 0, None, 0), (0, 0, 0, 0, None), ("10", 0, 0, 0, 0),
    (0, "40", 0, 0, 0), (0, 0, "10", 0, 0), (0, 0, 0, "10", 0), (0, 0, 0, 0, "30"),
])
def test_total_score_invalid_types(args):
    with pytest.raises((TypeError, ValueError)):
        calc.total_score(*args)


def test_total_score_nan():
    assert math.isnan(calc.total_score(float("nan"), 0, 0, 0, 0))


def test_total_score_infinity():
    with pytest.raises(ValueError):
        calc.total_score(float("inf"), 0, 0, 0, 0)


@pytest.mark.parametrize("args", [
    (False, False, False, False, False), (True, True, True, True, True),
])
def test_total_score_boolean_values(args):
    assert 0 <= calc.total_score(*args) <= 100


@pytest.mark.parametrize("args", [
    (0, 0, 0, 0, 0), (10, 40, 10, 10, 30), (5, 20, 5, 5, 15), (10, 0, 10, 10, 0),
])
def test_total_score_result_range(args):
    assert 0 <= calc.total_score(*args) <= 100


# ===== Давталт 1 (ChatGPT): хамралтаар хэмжигддэггүй цоорхой =====
XF_LAB = pytest.mark.xfail(strict=True, reason="calc.py лабыг >50 гэж шалгадаг, спект 0-40")


@pytest.mark.parametrize("score, expected", [
    (59.999999, "F"), (60.000001, "D"), (69.999999, "D"), (70.000001, "C"),
    (79.999999, "C"), (80.000001, "B"), (89.999999, "B"), (90.000001, "A"), (99.999999, "A"),
])
def test_it_letter_grade_float_precision(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [float("inf"), -float("inf")])
def test_it_letter_grade_infinite(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@pytest.mark.parametrize("score", [0.0, 60.0, 70.0, 80.0, 90.0, 100.0])
def test_it_letter_grade_int_float_equiv(score):
    assert calc.letter_grade(int(score)) == calc.letter_grade(score)


@pytest.mark.parametrize("scores", [[89.999999, 79.999999], [90.000001, 80.000001], [59.999999, 60.000001]])
def test_it_gpa_float_precision(scores):
    assert 0 <= calc.gpa(scores) <= 4


def test_it_gpa_int_float_equiv():
    assert calc.gpa([0, 60, 70, 80, 90, 100]) == calc.gpa([0.0, 60.0, 70.0, 80.0, 90.0, 100.0])


@pytest.mark.parametrize("gpa_val, credits, expected", [
    (3.799999, 15, 70), (3.800001, 15, 100), (3.399999, 12, 50),
    (3.400001, 12, 70), (2.999999, 20, 0), (3.000001, 0, 50),
])
def test_it_scholarship_float_boundaries(gpa_val, credits, expected):
    assert calc.scholarship(gpa_val, credits, False) == expected


def test_it_scholarship_result_invariant():
    for g in [0, 1, 2, 3, 3.4, 3.8, 4]:
        for c in [0, 1, 11, 12, 14, 15, 30]:
            for v in [True, False]:
                assert calc.scholarship(g, c, v) in (0, 50, 70, 100)


@XF_LAB
@pytest.mark.parametrize("args", [
    (10, 40.000001, 10, 10, 30), (10, 40.01, 10, 10, 30), (10, 40.5, 10, 10, 30),
    (10, 41, 10, 10, 30), (10, 50, 10, 10, 30),
])
def test_it_total_score_lab_must_not_exceed_40(args):
    with pytest.raises(ValueError):
        calc.total_score(*args)


@pytest.mark.parametrize("args", [
    (9.999999, 39.999999, 9.999999, 9.999999, 29.999999),
    (0.000001, 0.000001, 0.000001, 0.000001, 0.000001),
    (5.5, 20.25, 5.5, 5.5, 15.5),
])
def test_it_total_score_fractional(args):
    r = calc.total_score(*args)
    assert math.isfinite(r) and 0 <= r <= 100


@pytest.mark.parametrize("args", [(0, 0, 0, 0, 0), (10, 40, 10, 10, 30), (5, 20, 5, 5, 15), (10, 0, 0, 0, 30), (0, 40, 10, 10, 0)])
def test_it_total_score_int_float_equiv(args):
    assert calc.total_score(*args) == pytest.approx(calc.total_score(*(float(a) for a in args)))
