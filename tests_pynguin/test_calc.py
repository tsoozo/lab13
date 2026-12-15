#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_13 = calc_.gpa(scores=[54.68, True])
    assert var_13 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_1():
    var_13 = calc_.gpa(scores=[54.68, True])
    assert var_13 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_23 = calc_.total_score(
        att=var_13, lab=var_13, quiz1=var_13, quiz2=var_13, exam=var_13
    )
    assert var_23 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises((ValueError, TypeError)):
        calc_.gpa(scores={})


def test_2():
    var_13 = calc_.gpa(scores=[54.68, True])
    assert var_13 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_23 = calc_.total_score(
        att=var_13, lab=var_13, quiz1=var_13, quiz2=var_13, exam=var_13
    )
    assert var_23 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_3():
    with pytest.raises((ValueError, TypeError)):
        calc_.gpa(scores=b"G\xbf\xff3\xc8\x1d\xf8m\xe5\xd1\xee\x9b")


def test_4():
    var_22 = calc_.scholarship(gpa_val=3.8, credits=True, has_violation=False)
    assert var_22 == 50
    var_51 = calc_.letter_grade(score=var_22)
    assert var_51 == "F"
    with pytest.raises((ValueError, TypeError)):
        calc_.total_score(
            att=var_22,
            lab=var_51,
            quiz1=var_51,
            quiz2=var_22,
            exam=b"J\xd78C\x9b\xa3\x16",
        )


def test_5():
    var_13 = calc_.gpa(scores=[54.68, True])
    assert var_13 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_23 = calc_.total_score(
        att=var_13, lab=var_13, quiz1=var_13, quiz2=var_13, exam=var_13
    )
    assert var_23 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises((ValueError, TypeError)):
        calc_.gpa(scores={-4391, "xmJ<D;dD"})


def test_6():
    var_16 = float
    with pytest.raises((ValueError, TypeError)):
        calc_.scholarship(gpa_val=-315.53, credits=var_16, has_violation=False)


def test_7():
    var_22 = calc_.scholarship(gpa_val=True, credits=False, has_violation=None)
    assert var_22 == 0


def test_8():
    with pytest.raises((ValueError, TypeError)):
        calc_.gpa(scores=b"D\x98c\x87:3e\xde\xfe\xcc\x7f\x0b\x08\x92`\x00U\xa9\xbb")


def test_9():
    var_13 = calc_.gpa(scores=[54.68, True])
    assert var_13 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_18 = lambda *args, **kwargs: [-1614]
    with pytest.raises((ValueError, TypeError)):
        calc_.total_score(
            att=var_13,
            lab=var_13,
            quiz1=56.45,
            quiz2={
                "Лаб 0-40 хоорондCACСорил 0-10 хоорондCДүнгүй голч бодох боломжгүй",
                -1010.73,
                "@{\t(G0anh>\x0c6kN!Fxg4",
            },
            exam=var_18,
        )


def test_10():
    var_13 = calc_.gpa(scores=[54.68, True])
    assert var_13 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_14 = calc_.scholarship(gpa_val=var_13, credits=var_13, has_violation=41)
    assert var_14 == 0


def test_11():
    var_22 = lambda *args, **kwargs: 816
    with pytest.raises((ValueError, TypeError)):
        calc_.scholarship(gpa_val=80, credits=var_22, has_violation=var_22)


def test_12():
    var_13 = calc_.gpa(scores=[54.68, True])
    assert var_13 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_14 = lambda *args, **kwargs: []
    with pytest.raises((ValueError, TypeError)):
        calc_.total_score(
            att=-240.48, lab=var_14, quiz1=var_13, quiz2=var_14, exam=1882.57
        )


def test_13():
    with pytest.raises((ValueError, TypeError)):
        calc_.gpa(scores=b"d^\x94\xb7\xb4Ku\x81\xb2W\x9a\x9f\xd2\xfb\x9b")


def test_14():
    with pytest.raises((ValueError, TypeError)):
        calc_.scholarship(
            gpa_val=False,
            credits=-151.96,
            has_violation={"Дүнгүй голч бодох боломжгүй": "$lkL1e'|[Df:"},
        )


def test_15():
    var_22 = calc_.scholarship(gpa_val=3.8, credits=True, has_violation=False)
    assert var_22 == 50


def test_16():
    var_13 = calc_.gpa(scores=[54.68, True])
    assert var_13 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_23 = calc_.total_score(
        att=var_13, lab=var_13, quiz1=var_13, quiz2=var_13, exam=var_13
    )
    assert var_23 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises((ValueError, TypeError)):
        calc_.total_score(att=True, lab=2039, quiz1=hash, quiz2=var_23, exam=var_13)


def test_17():
    with pytest.raises((ValueError, TypeError)):
        calc_.gpa(scores=b"\tV\xae\xf2\x11)i\n\x0br5\xca")


def test_18():
    var_22 = calc_.scholarship(gpa_val=3.8, credits=True, has_violation=False)
    assert var_22 == 50
    var_61 = 3023.36
    with pytest.raises((ValueError, TypeError)):
        calc_.total_score(att=False, lab=False, quiz1=False, quiz2=var_61, exam=var_61)


def test_19():
    var_13 = calc_.gpa(scores=[54.68, True])
    assert var_13 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises((ValueError, TypeError)):
        calc_.total_score(
            att=var_13, lab=var_13, quiz1=var_13, quiz2=-4568, exam=var_13
        )


def test_20():
    var_13 = calc_.gpa(scores=[54.68, True])
    assert var_13 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises((ValueError, TypeError)):
        calc_.total_score(
            att=var_13, lab=var_13, quiz1=var_13, quiz2=var_13, exam=-1901
        )


def test_21():
    var_13 = calc_.gpa(scores=[54.68, True])
    assert var_13 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_23 = calc_.total_score(
        att=var_13, lab=var_13, quiz1=var_13, quiz2=var_13, exam=var_13
    )
    assert var_23 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises((ValueError, TypeError)):
        calc_.total_score(
            att=var_13,
            lab=var_13,
            quiz1=-1784.47,
            quiz2=b"\x81\xd95\x8e%\xb5",
            exam=var_13,
        )


def test_22():
    var_13 = calc_.gpa(scores=[54.68, True])
    assert var_13 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_23 = calc_.total_score(
        att=var_13, lab=var_13, quiz1=var_13, quiz2=var_13, exam=var_13
    )
    assert var_23 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises((ValueError, TypeError)):
        calc_.total_score(
            att=var_23,
            lab=-815.9,
            quiz1=var_13,
            quiz2=calc_.gpa,
            exam=(1080.81, -793.31, var_23),
        )


@pytest.mark.xfail(strict=True)
def test_23():
    var_22 = calc_.scholarship(gpa_val=3.8, credits=1481.1, has_violation=False)
    assert var_22 == 100
    var_67 = lambda *args, **kwargs: "Сорил 0-10 хооронд"
    calc_.scholarship(
        gpa_val=var_67, credits=complex(-819.521, -3380.5123749), has_violation=var_67
    )


def test_24():
    var_83 = 7.62671409762109
    with pytest.raises((ValueError, TypeError)):
        calc_.total_score(att=var_83, lab=var_83, quiz1=var_83, quiz2=var_83, exam=577)
