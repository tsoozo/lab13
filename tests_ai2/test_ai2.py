import random
import pytest
from calc import gpa, letter_grade, scholarship, total_score


class TestLetterGrade:
    @pytest.mark.parametrize("score, expected", [
        (0, "F"), (0.01, "F"), (59.99, "F"), (60, "D"), (69.99, "D"), (70, "C"),
        (79.99, "C"), (80, "B"), (89.99, "B"), (90, "A"), (99.99, "A"), (100, "A"),
    ])
    def test_boundaries(self, score, expected):
        assert letter_grade(score) == expected

    @pytest.mark.parametrize("score, expected", [(30, "F"), (65, "D"), (75, "C"), (85, "B"), (95, "A")])
    def test_equivalence_classes(self, score, expected):
        assert letter_grade(score) == expected

    @pytest.mark.parametrize("score", [-0.01, -1, -100, 100.01, 101, 1000])
    def test_out_of_range_raises(self, score):
        with pytest.raises(ValueError):
            letter_grade(score)

    def test_result_always_valid_letter(self):
        rnd = random.Random(13)
        for _ in range(2000):
            assert letter_grade(rnd.uniform(0, 100)) in {"A", "B", "C", "D", "F"}


class TestGpa:
    def test_empty_list_raises(self):
        with pytest.raises(ValueError):
            gpa([])

    @pytest.mark.parametrize("scores, expected", [
        ([100], 4.0), ([90], 4.0), ([89.99], 3.0), ([80], 3.0), ([70], 2.0),
        ([60], 1.0), ([59.99], 0.0), ([0], 0.0), ([90, 80], 3.5),
        ([90, 80, 70, 60, 50], 2.0), ([100, 0], 2.0), ([95, 95, 95, 95], 4.0),
    ])
    def test_values(self, scores, expected):
        assert gpa(scores) == pytest.approx(expected)

    @pytest.mark.parametrize("scores", [[90, -1], [101], [50, 100.01]])
    def test_invalid_score_in_list_raises(self, scores):
        with pytest.raises(ValueError):
            gpa(scores)

    def test_result_range_0_to_4(self):
        rnd = random.Random(42)
        for _ in range(500):
            scores = [rnd.uniform(0, 100) for _ in range(rnd.randint(1, 10))]
            assert 0 <= gpa(scores) <= 4


class TestScholarship:
    @pytest.mark.parametrize("g, credits, expected", [
        (3.8, 15, 100), (4.0, 30, 100), (3.8, 14, 70), (3.79, 15, 70),
        (3.4, 12, 70), (3.4, 11, 50), (3.39, 12, 50), (3.8, 11, 50),
        (3.0, 0, 50), (3.39, 100, 50), (2.99, 30, 0), (0, 0, 0),
    ])
    def test_decision_table(self, g, credits, expected):
        assert scholarship(g, credits, False) == expected

    @pytest.mark.parametrize("g, credits", [(4.0, 30), (3.8, 15), (3.4, 12), (3.0, 0), (0, 0)])
    def test_violation_gives_zero(self, g, credits):
        assert scholarship(g, credits, True) == 0

    @pytest.mark.parametrize("g, credits", [(-0.01, 15), (-1, 15), (4.01, 15), (5, 15), (3.5, -1), (3.5, -0.01)])
    def test_invalid_input_raises(self, g, credits):
        with pytest.raises(ValueError):
            scholarship(g, credits, False)

    def test_valid_edges_do_not_raise(self):
        assert scholarship(0, 0, False) == 0
        assert scholarship(4, 0, False) == 50

    def test_result_in_allowed_set(self):
        rnd = random.Random(7)
        for _ in range(1000):
            r = scholarship(rnd.uniform(0, 4), rnd.randint(0, 40), rnd.random() < 0.3)
            assert r in {0, 50, 70, 100}


MAX = {"att": 10, "lab": 40, "quiz1": 10, "quiz2": 10, "exam": 30}
NAMES = list(MAX)


def _args(**over):
    base = {k: 0 for k in NAMES}
    base.update(over)
    return [base[k] for k in NAMES]


class TestTotalScore:
    def test_all_min(self):
        assert total_score(0, 0, 0, 0, 0) == 0

    def test_all_max_is_100(self):
        assert total_score(10, 40, 10, 10, 30) == 100

    def test_typical(self):
        assert total_score(8, 30, 7, 9, 21) == 75

    @pytest.mark.parametrize("name", NAMES)
    def test_component_upper_bound_ok(self, name):
        assert total_score(*_args(**{name: MAX[name]})) == MAX[name]

    @pytest.mark.parametrize("name", [pytest.param(n, marks=pytest.mark.xfail(strict=True, reason="calc.py лабыг >50 гэж шалгадаг, спект 0-40")) if n == "lab" else n for n in NAMES])
    @pytest.mark.parametrize("delta", [0.01, 1])
    def test_component_above_max_raises(self, name, delta):
        with pytest.raises(ValueError):
            total_score(*_args(**{name: MAX[name] + delta}))

    @pytest.mark.parametrize("name", NAMES)
    @pytest.mark.parametrize("value", [-0.01, -1])
    def test_component_below_zero_raises(self, name, value):
        with pytest.raises(ValueError):
            total_score(*_args(**{name: value}))

    @pytest.mark.xfail(strict=True, reason="calc.py лабыг >50 гэж шалгадаг, спект 0-40")
    @pytest.mark.parametrize("lab", [40.01, 41, 45, 50])
    def test_lab_over_40_raises(self, lab):
        with pytest.raises(ValueError):
            total_score(10, lab, 10, 10, 30)

    @pytest.mark.parametrize("lab", [0, 20, 39.99, 40])
    def test_result_within_0_100_on_lab_grid(self, lab):
        assert 0 <= total_score(10, lab, 10, 10, 30) <= 100

    @pytest.mark.xfail(strict=True, reason="calc.py лабыг >50 гэж шалгадаг, спект 0-40")
    def test_result_always_0_100_random(self):
        rnd = random.Random(2026)
        for _ in range(5000):
            vals = [rnd.uniform(-2, MAX[k] * 1.3) for k in NAMES]
            valid = all(0 <= v <= MAX[k] for v, k in zip(vals, NAMES))
            if valid:
                r = total_score(*vals)
                assert 0 <= r <= 100, f"{vals} -> {r}"
            else:
                with pytest.raises(ValueError):
                    total_score(*vals)
