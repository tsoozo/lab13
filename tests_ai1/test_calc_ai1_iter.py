"""Лаб 13 — НЭМЭЛТ тестүүд: 100% coverage-ийн үлдээсэн цоорхой.

Coverage нь "мөр/салаа ажилласан уу" гэдгийг хэмждэг. Харин
"зөв утга буцаасан уу", "буруу оролтыг татгалзсан уу" гэдгийг хэмждэггүй.
Энд дараах ангиллыг шалгана:
  1. Float-ын нарийн заагууд (math.nextafter)
  2. NaN / inf — харьцуулалт бүр False болдог тул шалгалтыг тойрч гардаг
  3. Буруу төрөл: None, str, bool, list
  4. Функц хоорондын интеграци (gpa -> scholarship, total_score -> letter_grade)
  5. Буцаах утгын төрөл, оролтыг өөрчлөхгүй байх
"""
import math

import pytest

import calc

BUG = pytest.mark.xfail(strict=True, reason="Нуугдсан алдаа: calc.py lab > 50 (спец: 40)")
# ЗАСВАР: AI спецификацид шууд заагаагүй шаардлага нэмсэн тестүүдийг (NaN, bool)
# устгалгүй xfail болгож тэмдэглэв — AI өөрөө "миний таамаг" гэж хүлээн зөвшөөрсөн.
SPEC_UNCLEAR = pytest.mark.xfail(strict=True, reason="Спецд тодорхойгүй (NaN/bool) — AI-ийн нэмсэн шаардлага")

NAN = float("nan")
INF = float("inf")


def just_below(x):
    return math.nextafter(x, -INF)


def just_above(x):
    return math.nextafter(x, INF)


# =============================================================================
# 1. Float-ын хамгийн нарийн заагууд
# =============================================================================
@pytest.mark.parametrize(
    "score, expected",
    [
        (just_below(90), "B"), (just_below(80), "C"),
        (just_below(70), "D"), (just_below(60), "F"),
        (just_above(0), "F"), (just_below(100), "A"),
        (89.999999999, "B"), (59.999999999, "F"),
        (90.0, "A"), (-0.0, "F"),
    ],
)
def test_letter_grade_float_precision_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [just_below(0), just_above(100), -1e-12, 100 + 1e-12])
def test_letter_grade_just_outside_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@pytest.mark.parametrize(
    "gpa_val, credits, expected",
    [
        (just_below(3.8), 15, 70),
        (just_below(3.4), 12, 50),
        (just_below(3.0), 30, 0),
        (3.8, 14.999, 70),        # бутархай кредит
        (3.4, 11.999, 50),
        (4.0, 15.0, 100),
    ],
)
def test_scholarship_float_precision_boundaries(gpa_val, credits, expected):
    assert calc.scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize("gpa_val, credits", [(just_above(4.0), 15), (just_below(0.0), 15), (3.5, -1e-9)])
def test_scholarship_just_outside_raises(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


@pytest.mark.parametrize(
    "field, value",
    [
        ("att", just_above(10)), pytest.param("lab", just_above(40), marks=BUG),
        ("quiz1", just_above(10)), ("quiz2", just_above(10)),
        ("exam", just_above(30)), ("exam", just_below(0)),
    ],
)
def test_total_score_float_just_outside_raises(field, value):
    args = dict(att=0, lab=0, quiz1=0, quiz2=0, exam=0)
    args[field] = value
    with pytest.raises(ValueError):
        calc.total_score(**args)


def test_total_score_float_inputs_sum_correctly():
    assert calc.total_score(9.5, 39.5, 9.5, 9.5, 29.5) == pytest.approx(97.5)
    assert calc.total_score(10.0, 40.0, 10.0, 10.0, 30.0) == 100


# =============================================================================
# 2. NaN / inf — "гадуур" утга, гэхдээ < > харьцуулалтыг тойрдог
# =============================================================================
@pytest.mark.parametrize("score", [pytest.param(NAN, marks=SPEC_UNCLEAR), INF, -INF])
def test_letter_grade_nan_inf_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@SPEC_UNCLEAR
def test_gpa_with_nan_score_raises():
    with pytest.raises(ValueError):
        calc.gpa([90, NAN])


@pytest.mark.parametrize("gpa_val, credits", [pytest.param(NAN, 15, marks=SPEC_UNCLEAR), pytest.param(3.9, NAN, marks=SPEC_UNCLEAR), (INF, 15), (-INF, 15)])
def test_scholarship_nan_inf_raises(gpa_val, credits):
    # gpa 0-4 муж, credits нь бодит тоо байх ёстой
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


@pytest.mark.parametrize("field", ["att", "lab", "quiz1", "quiz2", "exam"])
@SPEC_UNCLEAR
def test_total_score_nan_raises(field):
    # Спец: буцаах утга ҮРГЭЛЖ 0-100. nan нь 0-100 биш.
    args = dict(att=0, lab=0, quiz1=0, quiz2=0, exam=0)
    args[field] = NAN
    with pytest.raises(ValueError):
        calc.total_score(**args)


@pytest.mark.parametrize("field", ["att", "lab", "quiz1", "quiz2", "exam"])
@pytest.mark.parametrize("value", [INF, -INF])
def test_total_score_inf_raises(field, value):
    args = dict(att=0, lab=0, quiz1=0, quiz2=0, exam=0)
    args[field] = value
    with pytest.raises(ValueError):
        calc.total_score(**args)


# =============================================================================
# 3. Буруу төрөл: None, str, list — ValueError эсвэл TypeError хүлээн зөвшөөрнө
# =============================================================================
BAD_TYPES = [None, "90", "", [90], {}, object()]


@pytest.mark.parametrize("bad", BAD_TYPES, ids=repr)
def test_letter_grade_bad_type_rejected(bad):
    with pytest.raises((TypeError, ValueError)):
        calc.letter_grade(bad)


@pytest.mark.parametrize("bad", [None, (), "", {}], ids=repr)
def test_gpa_empty_like_containers_raise(bad):
    with pytest.raises((TypeError, ValueError)):
        calc.gpa(bad)


@pytest.mark.parametrize("scores", [[90, None], ["90"], [[90]]], ids=repr)
def test_gpa_bad_element_type_rejected(scores):
    with pytest.raises((TypeError, ValueError)):
        calc.gpa(scores)


def test_gpa_accepts_tuple():
    assert calc.gpa((90, 80)) == pytest.approx(3.5)


@pytest.mark.parametrize("gpa_val, credits", [(None, 15), ("3.9", 15), (3.9, None), (3.9, "15")], ids=repr)
def test_scholarship_bad_type_rejected(gpa_val, credits):
    with pytest.raises((TypeError, ValueError)):
        calc.scholarship(gpa_val, credits, False)


@pytest.mark.parametrize("field", ["att", "lab", "quiz1", "quiz2", "exam"])
@pytest.mark.parametrize("bad", [None, "5", [5]], ids=repr)
def test_total_score_bad_type_rejected(field, bad):
    args = dict(att=0, lab=0, quiz1=0, quiz2=0, exam=0)
    args[field] = bad
    with pytest.raises((TypeError, ValueError)):
        calc.total_score(**args)


# --- bool: Python-д bool нь int-ийн дэд анги (True == 1) ---------------------
# Спецификаци bool-ыг шууд хориглоогүй. Оноо/кредит болгон bool дамжуулах нь
# дуудагчийн алдаа гэж үзэж татгалзахыг шаардав.
@pytest.mark.parametrize("value", [True, False])
@SPEC_UNCLEAR
def test_letter_grade_rejects_bool(value):
    with pytest.raises((TypeError, ValueError)):
        calc.letter_grade(value)


@pytest.mark.parametrize("field", ["att", "lab", "quiz1", "quiz2", "exam"])
@SPEC_UNCLEAR
def test_total_score_rejects_bool(field):
    args = dict(att=0, lab=0, quiz1=0, quiz2=0, exam=0)
    args[field] = True
    with pytest.raises((TypeError, ValueError)):
        calc.total_score(**args)


# has_violation-ийн truthy/falsy утгууд — спец "зөрчилтэй бол" гэдэг
@pytest.mark.parametrize("flag, expected", [(1, 0), (0, 100), (None, 100)])
def test_scholarship_violation_truthiness(flag, expected):
    assert calc.scholarship(4.0, 30, flag) == expected


# =============================================================================
# 4. Интеграци — функцуудыг хооронд нь холбох
# =============================================================================
@pytest.mark.parametrize(
    "scores, credits, expected",
    [
        ([95, 95, 95, 95, 85], 15, 100),   # 19/5 = 3.8 яг зааг
        ([95, 95, 85, 85, 85], 12, 70),    # 17/5 = 3.4 яг зааг
        ([85, 85, 85], 0, 50),             # 3.0 яг зааг
        ([95, 95, 95, 85, 85], 14, 70),    # 3.6, кредит дутуу
        ([75, 75, 85], 30, 0),             # 2.33
    ],
)
def test_gpa_feeds_scholarship(scores, credits, expected):
    assert calc.scholarship(calc.gpa(scores), credits, False) == expected


def test_gpa_result_always_valid_scholarship_input():
    for scores in ([0], [100], [100] * 7 + [0] * 3, [59.99, 60, 70, 80, 90, 100]):
        g = calc.gpa(scores)
        assert 0 <= g <= 4
        calc.scholarship(g, 0, False)  # ValueError гарах ёсгүй


@pytest.mark.parametrize(
    "parts, expected",
    [
        ((10, 40, 10, 10, 30), "A"),
        ((10, 40, 10, 10, 19.99), "B"),
        ((0, 0, 0, 0, 0), "F"),
        ((10, 30, 10, 10, 0), "D"),
    ],
)
def test_total_score_feeds_letter_grade(parts, expected):
    assert calc.letter_grade(calc.total_score(*parts)) == expected


# =============================================================================
# 5. Буцаах утгын төрөл, side effect
# =============================================================================
@pytest.mark.parametrize("score", [0, 59.99, 60, 75, 85, 100])
def test_letter_grade_returns_valid_letter(score):
    result = calc.letter_grade(score)
    assert isinstance(result, str) and result in {"A", "B", "C", "D", "F"}


def test_gpa_returns_float():
    assert isinstance(calc.gpa([90, 80]), float)
    assert isinstance(calc.gpa([100]), float)


def test_gpa_does_not_mutate_input():
    scores = [90, 80, 70]
    snapshot = list(scores)
    calc.gpa(scores)
    assert scores == snapshot


def test_scholarship_returns_only_defined_amounts():
    for g in (0, 2.99, 3.0, 3.4, 3.8, 4.0):
        for c in (0, 12, 15, 30):
            for v in (True, False):
                assert calc.scholarship(g, c, v) in {0, 50, 70, 100}
