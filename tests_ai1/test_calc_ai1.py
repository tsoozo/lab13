"""Лаб 13 — calc модулийн pytest тестүүд (спецификаци = oracle)."""
import pytest

import calc

BUG = pytest.mark.xfail(strict=True, reason="Нуугдсан алдаа: calc.py lab > 50 (спец: 40)")


# ---------------------------------------------------------------- letter_grade
@pytest.mark.parametrize(
    "score, expected",
    [
        (0, "F"), (0.01, "F"), (59.99, "F"),
        (60, "D"), (60.01, "D"), (69.99, "D"),
        (70, "C"), (79.99, "C"),
        (80, "B"), (89.99, "B"),
        (90, "A"), (99.99, "A"), (100, "A"),
    ],
    ids=lambda v: str(v),
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, 100.01, 101, float("-inf"), float("inf")])
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# ------------------------------------------------------------------------- gpa
@pytest.mark.parametrize(
    "scores, expected",
    [
        ([100], 4.0),
        ([0], 0.0),
        ([90, 80, 70, 60, 59.99], 2.0),   # (4+3+2+1+0)/5
        ([95, 85], 3.5),
        ([89.99, 90], 3.5),               # B + A зааг
        ([60, 59.99], 0.5),               # D + F зааг
    ],
)
def test_gpa_average(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


def test_gpa_empty_list_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize("scores", [[90, -1], [100.01], [80, 101, 70]])
def test_gpa_invalid_score_raises(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


# ----------------------------------------------------------------- scholarship
@pytest.mark.parametrize(
    "gpa_val, credits, expected",
    [
        # 100% — gpa>=3.8 ба credits>=15
        (3.8, 15, 100), (4.0, 30, 100),
        # зааг доор → 70% руу унана
        (3.79, 15, 70), (3.8, 14, 70),
        # 70% — gpa>=3.4 ба credits>=12
        (3.4, 12, 70), (3.79, 14, 70),
        # 70%-ийн зааг доор → 50%
        (3.39, 12, 50), (3.4, 11, 50), (3.8, 11, 50),
        # 50% — gpa>=3.0 (кредит хамаарахгүй)
        (3.0, 0, 50), (3.39, 100, 50),
        # бусад 0
        (2.99, 30, 0), (0, 0, 0),
    ],
)
def test_scholarship_tiers(gpa_val, credits, expected):
    assert calc.scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize("gpa_val, credits", [(4.0, 30), (3.8, 15), (3.0, 0), (0, 0)])
def test_scholarship_violation_is_zero(gpa_val, credits):
    assert calc.scholarship(gpa_val, credits, True) == 0


@pytest.mark.parametrize(
    "gpa_val, credits",
    [(-0.01, 15), (4.01, 15), (5, 20), (3.5, -1), (-1, -1)],
)
def test_scholarship_invalid_input_raises(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


# ----------------------------------------------------------------- total_score
VALID_MIN = dict(att=0, lab=0, quiz1=0, quiz2=0, exam=0)
VALID_MAX = dict(att=10, lab=40, quiz1=10, quiz2=10, exam=30)


def test_total_score_min_is_zero():
    assert calc.total_score(**VALID_MIN) == 0


def test_total_score_max_is_hundred():
    assert calc.total_score(**VALID_MAX) == 100


def test_total_score_typical():
    assert calc.total_score(8, 32, 7, 9, 24) == 80


# Талбар бүрийн зөвшөөрөгдөх дээд/доод заагийг тусад нь шалгана
@pytest.mark.parametrize(
    "field, value",
    [
        ("att", 0), ("att", 10),
        ("lab", 0), ("lab", 40),
        ("quiz1", 0), ("quiz1", 10),
        ("quiz2", 0), ("quiz2", 10),
        ("exam", 0), ("exam", 30),
    ],
)
def test_total_score_field_boundaries_accepted(field, value):
    args = {**VALID_MIN, field: value}
    assert calc.total_score(**args) == value


@pytest.mark.parametrize(
    "field, value",
    [
        ("att", -1), ("att", 11), ("att", 10.01),
        ("lab", -1), pytest.param("lab", 41, marks=BUG), pytest.param("lab", 40.01, marks=BUG), pytest.param("lab", 50, marks=BUG),
        ("quiz1", -1), ("quiz1", 11),
        ("quiz2", -1), ("quiz2", 11),
        ("exam", -1), ("exam", 31), ("exam", 30.01),
    ],
)
def test_total_score_out_of_range_raises(field, value):
    args = {**VALID_MIN, field: value}
    with pytest.raises(ValueError):
        calc.total_score(**args)


# Инвариант: зөв оролт бүрт үр дүн ҮРГЭЛЖ 0-100
@pytest.mark.parametrize("att", [0, 10])
@pytest.mark.parametrize("lab", [0, 20, 40])
@pytest.mark.parametrize("quiz1", [0, 10])
@pytest.mark.parametrize("quiz2", [0, 10])
@pytest.mark.parametrize("exam", [0, 30])
def test_total_score_always_within_0_100(att, lab, quiz1, quiz2, exam):
    assert 0 <= calc.total_score(att, lab, quiz1, quiz2, exam) <= 100


# Инвариант: функц ValueError өгөөгүй л бол 0-100 буцаах ёстой
@pytest.mark.parametrize("lab", [40, pytest.param(41, marks=BUG), pytest.param(45, marks=BUG), pytest.param(50, marks=BUG)])
def test_total_score_never_exceeds_100_when_accepted(lab):
    try:
        result = calc.total_score(**{**VALID_MAX, "lab": lab})
    except ValueError:
        return
    assert result <= 100, f"lab={lab} хүлээн авагдаж, нийт оноо {result} болсон"