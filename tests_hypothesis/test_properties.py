import pytest
from hypothesis import given, example, strategies as st
import calc

scores = st.floats(0, 100, allow_nan=False)
G = {"A": 4, "B": 3, "C": 2, "D": 1, "F": 0}

def oracle(s):
    return "A" if s >= 90 else "B" if s >= 80 else "C" if s >= 70 else "D" if s >= 60 else "F"

@given(scores)  # oracle
def test_letter_matches_spec(s):
    assert calc.letter_grade(s) == oracle(s)

@given(scores, scores)  # монотон
def test_letter_monotonic(a, b):
    lo, hi = sorted([a, b])
    assert G[calc.letter_grade(lo)] <= G[calc.letter_grade(hi)]

@given(st.lists(scores, min_size=1))  # муж
def test_gpa_range(xs):
    assert 0 <= calc.gpa(xs) <= 4

@given(scores, st.integers(1, 20))  # инвариант: ижил дүн давтахад голч өөрчлөгдөхгүй
def test_gpa_repeat(s, n):
    assert calc.gpa([s] * n) == G[calc.letter_grade(s)]

@given(st.floats(0, 4), st.integers(0, 40))  # зөрчилтэй бол 0
def test_violation_zero(g, c):
    assert calc.scholarship(g, c, True) == 0

@given(st.integers(0, 10), st.integers(0, 40), st.integers(0, 10), st.integers(0, 10), st.integers(0, 30))  # муж
def test_total_range(a, l, q1, q2, e):
    assert 0 <= calc.total_score(a, l, q1, q2, e) <= 100

LIMITS = {"att": 10, "lab": 40, "quiz1": 10, "quiz2": 10, "exam": 30}

@pytest.mark.parametrize("field", [f for f in LIMITS if f != "lab"])
@given(data=st.data())  # алдааны гэрээ: талбар бүрийг тусад нь мужаас гаргана
def test_total_error_contract(field, data):
    args = {k: data.draw(st.integers(0, v)) for k, v in LIMITS.items()}
    args[field] = data.draw(st.one_of(st.integers(-100, -1), st.integers(LIMITS[field] + 1, 200)))
    with pytest.raises(ValueError):
        calc.total_score(**args)

@pytest.mark.xfail(strict=True, reason="calc.py лабыг >50 гэж шалгадаг, спект 0-40")
@example(lab=41)
@given(lab=st.integers(41, 50))
def test_total_lab_upper_bound(lab):
    with pytest.raises(ValueError):
        calc.total_score(0, lab, 0, 0, 0)

@given(lab=st.integers(-100, -1))
def test_total_lab_lower_bound(lab):
    with pytest.raises(ValueError):
        calc.total_score(0, lab, 0, 0, 0)
