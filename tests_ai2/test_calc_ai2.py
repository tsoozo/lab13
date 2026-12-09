
import pytest
import calc

BUG = pytest.mark.xfail(strict=True, reason="Нуугдсан алдаа: calc.py lab > 50 (спец: 40)")


# -------------------------
# letter_grade()
# -------------------------

@pytest.mark.parametrize(
    "score, expected",
    [
        (0, "F"),
        (59.99, "F"),
        (60, "D"),
        (69.99, "D"),
        (70, "C"),
        (79.99, "C"),
        (80, "B"),
        (89.99, "B"),
        (90, "A"),
        (100, "A"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, 100.01, 101])
def test_letter_grade_invalid_scores(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# -------------------------
# gpa()
# -------------------------

@pytest.mark.parametrize(
    "scores, expected",
    [
        ([90], 4.0),
        ([80], 3.0),
        ([70], 2.0),
        ([60], 1.0),
        ([59.99], 0.0),
        ([90, 80], 3.5),
        ([90, 80, 70, 60, 50], 2.0),
        ([100, 100, 100], 4.0),
        ([0, 0, 0], 0.0),
    ],
)
def test_gpa_calculation(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


def test_gpa_empty_list():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize(
    "scores",
    [
        [-1],
        [101],
        [90, -1],
        [80, 120],
    ],
)
def test_gpa_invalid_scores(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


# -------------------------
# scholarship()
# -------------------------

@pytest.mark.parametrize(
    "gpa_val, credits, expected",
    [
        (3.8, 15, 100),
        (4.0, 20, 100),
        (3.8, 14, 70),
        (3.4, 12, 70),
        (3.4, 11, 50),
        (3.0, 0, 50),
        (2.99, 20, 0),
        (0, 0, 0),
        (3.79, 15, 70),
        (3.99, 12, 70),
    ],
)
def test_scholarship_thresholds(gpa_val, credits, expected):
    assert calc.scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (4.0, 15),
        (3.8, 15),
        (3.4, 12),
        (3.0, 10),
        (0, 0),
    ],
)
def test_scholarship_violation_overrides_all(gpa_val, credits):
    assert calc.scholarship(gpa_val, credits, True) == 0


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (-0.01, 15),
        (4.01, 15),
        (-1, 0),
        (2.5, -1),
        (4.1, -5),
    ],
)
def test_scholarship_invalid_inputs(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


@pytest.mark.parametrize(
    "gpa_val, credits, expected",
    [
        (0, 0, 0),
        (4, 0, 50),
        (3.8, 0, 50),
        (3.4, 0, 50),
        (3.0, 0, 50),
    ],
)
def test_scholarship_valid_input_boundaries(gpa_val, credits, expected):
    assert calc.scholarship(gpa_val, credits, False) == expected


# -------------------------
# total_score()
# -------------------------

@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam, expected",
    [
        (0, 0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30, 100),
        (5, 20, 5, 5, 15, 50),
        (10, 0, 0, 0, 0, 10),
        (0, 40, 0, 0, 0, 40),
        (0, 0, 10, 0, 0, 10),
        (0, 0, 0, 10, 0, 10),
        (0, 0, 0, 0, 30, 30),
    ],
)
def test_total_score_calculation(
    att, lab, quiz1, quiz2, exam, expected
):
    assert calc.total_score(att, lab, quiz1, quiz2, exam) == expected


@pytest.mark.parametrize(
    "args",
    [
        (-1, 20, 5, 5, 15),
        (11, 20, 5, 5, 15),
        (0, -1, 5, 5, 15),
        pytest.param((0, 41, 5, 5, 15), marks=BUG),
        (0, 20, -1, 5, 15),
        (0, 20, 11, 5, 15),
        (0, 20, 5, -1, 15),
        (0, 20, 5, 11, 15),
        (0, 20, 5, 5, -1),
        (0, 20, 5, 5, 31),
    ],
)
def test_total_score_invalid_inputs(args):
    with pytest.raises(ValueError):
        calc.total_score(*args)


def test_total_score_maximum_is_100():
    result = calc.total_score(10, 40, 10, 10, 30)
    assert 0 <= result <= 100
    assert result == 100


@BUG
def test_total_score_never_exceeds_100():
    result = calc.total_score(10, 50, 10, 10, 30)
    assert 0 <= result <= 100


# -------------------------
# Regression / combined tests
# -------------------------

def test_gpa_and_letter_grade_consistency():
    scores = [95, 85, 75, 65, 55]
    assert calc.gpa(scores) == pytest.approx(2.0)


def test_scholarship_with_gpa_from_scores():
    scores = [90, 90, 90, 90]
    student_gpa = calc.gpa(scores)
    assert calc.scholarship(student_gpa, 15, False) == 100


def test_total_score_all_components_at_boundaries():
    result = calc.total_score(10, 40, 10, 10, 30)
    assert result == sum([10, 40, 10, 10, 30])
