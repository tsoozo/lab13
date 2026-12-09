"""Хэсэг B: Hypothesis — шинж чанарт суурилсан тестүүд (calc.py-гийн спецификацид тулгуурласан)."""
from hypothesis import given, strategies as st
import pytest
import calc

GRADES = {"A", "B", "C", "D", "F"}
# Спецификацийн мужаас ӨРГӨН авсан үүсгэгчүүд
wide_score = st.floats(min_value=-50, max_value=150, allow_nan=False)
valid_score = st.floats(min_value=0, max_value=100, allow_nan=False)


# 1. Гаралтын олонлог: letter_grade зөвхөн A-F буцаана
@given(score=valid_score)
def test_letter_grade_in_valid_set(score):
    assert calc.letter_grade(score) in GRADES


# 2. Алдааны гэрээ: 0-100-ийн гадуурх оноонд ValueError
@given(score=wide_score)
def test_letter_grade_error_contract(score):
    if 0 <= score <= 100:
        assert calc.letter_grade(score) in GRADES
    else:
        with pytest.raises(ValueError):
            calc.letter_grade(score)


# 3. Монотон: оноо өсөхөд үсгэн дүн муудахгүй
@given(a=valid_score, b=valid_score)
def test_letter_grade_monotonic(a, b):
    order = "FDCBA"
    lo, hi = min(a, b), max(a, b)
    assert order.index(calc.letter_grade(lo)) <= order.index(calc.letter_grade(hi))


# 4. Муж/инвариант: gpa үргэлж 0-4 хооронд; хоосон жагсаалтад ValueError (алдааны гэрээ)
@given(scores=st.lists(valid_score, min_size=0, max_size=20))
def test_gpa_in_range(scores):
    if not scores:
        with pytest.raises(ValueError):
            calc.gpa(scores)
    else:
        assert 0 <= calc.gpa(scores) <= 4


# 5. Метаморф: дүнгүүдийн дарааллыг сольж эсвэл жагсаалтыг давхарлахад gpa өөрчлөгдөхгүй
@given(scores=st.lists(valid_score, min_size=1, max_size=20))
def test_gpa_metamorphic(scores):
    g = calc.gpa(scores)
    assert calc.gpa(list(reversed(scores))) == pytest.approx(g)
    assert calc.gpa(scores + scores) == pytest.approx(g)


# 6. Гаралтын олонлог + алдааны гэрээ: scholarship зөвхөн {0,50,70,100}, зөрчилтэй бол 0;
#    gpa 0-4, credits 0+ гадуур бол ValueError (мужаас ӨРГӨН үүсгэлт)
@given(g=st.floats(min_value=-2, max_value=6, allow_nan=False),
       credits=st.integers(min_value=-10, max_value=40),
       violation=st.booleans())
def test_scholarship_output_set(g, credits, violation):
    if g < 0 or g > 4 or credits < 0:
        with pytest.raises(ValueError):
            calc.scholarship(g, credits, violation)
        return
    result = calc.scholarship(g, credits, violation)
    assert result in {0, 50, 70, 100}
    if violation:
        assert result == 0


# 7. Монотон: gpa өсөхөд тэтгэлэг буурахгүй
@given(g1=st.floats(min_value=0, max_value=4, allow_nan=False),
       g2=st.floats(min_value=0, max_value=4, allow_nan=False),
       credits=st.integers(min_value=0, max_value=40))
def test_scholarship_monotonic_in_gpa(g1, g2, credits):
    lo, hi = min(g1, g2), max(g1, g2)
    assert calc.scholarship(lo, credits, False) <= calc.scholarship(hi, credits, False)


# 8. Алдааны гэрээ: total_score — оролт бүрийг мужаас ӨРГӨН (-5..60) авч, бусдыг хүчинтэй байлгана.
#    Спецификаци: ирц 0-10, лаб 0-40, сорил 0-10, шалгалт 0-30; гадуур бол ValueError
LIMITS = {"att": 10, "lab": 40, "quiz1": 10, "quiz2": 10, "exam": 30}


@pytest.mark.parametrize("field", list(LIMITS))
@given(data=st.data())
def test_total_score_error_contract(field, data):
    args = {k: data.draw(st.integers(0, hi), label=k) for k, hi in LIMITS.items()}
    args[field] = data.draw(st.integers(-5, 60), label=f"{field} (өргөн)")
    if 0 <= args[field] <= LIMITS[field]:
        assert 0 <= calc.total_score(**args) <= 100
    else:
        with pytest.raises(ValueError):
            calc.total_score(**args)


# 9. Муж/инвариант: total_score амжилттай буцаасан бол ҮРГЭЛЖ 0-100 (лабыг өргөн мужаас)
@given(att=st.integers(0, 10), lab=st.integers(-5, 60), q1=st.integers(0, 10),
       q2=st.integers(0, 10), exam=st.integers(0, 30))
def test_total_score_always_0_100(att, lab, q1, q2, exam):
    try:
        result = calc.total_score(att, lab, q1, q2, exam)
    except ValueError:
        return
    assert 0 <= result <= 100


# 10. Метаморф: хүчинтэй мужид шалгалтын оноог 1-ээр нэмэхэд нийт оноо яг 1-ээр өснө
@given(att=st.integers(0, 10), lab=st.integers(0, 40), q1=st.integers(0, 10),
       q2=st.integers(0, 10), exam=st.integers(0, 29))
def test_total_score_metamorphic_exam_plus_one(att, lab, q1, q2, exam):
    before = calc.total_score(att, lab, q1, q2, exam)
    after = calc.total_score(att, lab, q1, q2, exam + 1)
    assert after == before + 1
