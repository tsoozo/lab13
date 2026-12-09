#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    with pytest.raises(ValueError):
        calc_.gpa(scores=None)


def test_1():
    var_0 = calc_.gpa(scores={60})
    assert var_0 == pytest.approx(1.0, abs=0.01, rel=0.01)


def test_2():
    with pytest.raises(ValueError):
        calc_.gpa(scores=(True, -2264, 3.8))


def test_3():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b'"\x10L\xa0\xcap\xb0\x84\xd6\xc3')


def test_4():
    var_0 = calc_.scholarship(gpa_val=True, credits=910.21, has_violation=())
    assert var_0 == 0


def test_5():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=-2374.07,
            credits=complex(-930.2814, -1071.2760757),
            has_violation=[686.76],
        )


def test_6():
    var_28 = 5.8771844313224975
    var_40 = calc_.total_score(
        att=True, lab=var_28, quiz1=var_28, quiz2=var_28, exam=var_28
    )
    assert var_40 == pytest.approx(24.50873772528999, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_40, credits=var_28, has_violation=var_28)


def test_7():
    var_28 = 3.8
    var_30 = calc_.total_score(
        att=True, lab=var_28, quiz1=var_28, quiz2=var_28, exam=var_28
    )
    assert var_30 == pytest.approx(16.2, abs=0.01, rel=0.01)


def test_8():
    var_27 = lambda *args, **kwargs: 2973
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-3359.59, lab=var_27, quiz1=-1948.59, quiz2=var_27, exam=[]
        )


def test_9():
    var_0 = calc_.scholarship(
        gpa_val=True, credits=2462.1, has_violation=complex(-1775.149995, -99.0)
    )
    assert var_0 == 0
    var_32 = calc_.scholarship(
        gpa_val=var_0, credits=var_0, has_violation=(False, -2088.48)
    )
    assert var_32 == 0


def test_10():
    var_0 = calc_.scholarship(gpa_val=True, credits=910.21, has_violation=())
    assert var_0 == 0
    var_24 = calc_.scholarship(
        gpa_val=var_0, credits=False, has_violation=complex(-1287.3358304, 3035.0264)
    )
    assert var_24 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0, lab=var_24, quiz1=var_24, quiz2=var_24, exam=1283.45
        )


def test_11():
    var_0 = calc_.scholarship(gpa_val=True, credits=910.21, has_violation=())
    assert var_0 == 0
    var_24 = calc_.scholarship(
        gpa_val=var_0, credits=False, has_violation=complex(-1287.3358304, 3035.0264)
    )
    assert var_24 == 0
    var_26 = bool
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0,
            lab=-928.32,
            quiz1={"Шалгалт 0-30 хооронд": -2863.0, "Сорил 0-10 хооронд": -2219},
            quiz2=var_0,
            exam=var_26,
        )


def test_12():
    var_28 = 3.8
    var_49 = calc_.scholarship(gpa_val=var_28, credits=var_28, has_violation=[])
    assert var_49 == 50
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_28,
            lab=var_28,
            quiz1=var_49,
            quiz2=var_28,
            exam=b"\xacK%\xd4\xdd\xf6H\xadN\xd6\xd4\xd7",
        )


def test_13():
    var_0 = calc_.scholarship(gpa_val=True, credits=910.21, has_violation=())
    assert var_0 == 0
    var_24 = calc_.scholarship(gpa_val=var_0, credits=3.0, has_violation=tuple)
    assert var_24 == 0
    var_25 = calc_.total_score(
        att=var_24, lab=var_0, quiz1=var_0, quiz2=var_24, exam=var_0
    )
    assert var_25 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0,
            lab=737,
            quiz1=2546.2,
            quiz2=b"\x88(\xc1\xbdR\xa4\x05\xab\xf6<1X?\xfb\xbd",
            exam=var_24,
        )


def test_14():
    var_28 = 14.91427094561719
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_28,
            lab=b"\x00\xcb\xfe\xf8\xc8O\x98w\xf4\x92\xf8-\xcc\\\xb8\xb7\x11",
            quiz1=(var_28, var_28),
            quiz2=("Дүнгүй голч бодох боломжгүй", var_28, 1538.33),
            exam=var_28,
        )


def test_15():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"QCD\xa9\xc3")


def test_16():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"[\x89\x87\x92\x1e\x80?N\xba-1\x19")


def test_17():
    var_0 = calc_.scholarship(gpa_val=True, credits=910.21, has_violation=())
    assert var_0 == 0
    var_24 = calc_.scholarship(
        gpa_val=var_0, credits=False, has_violation=complex(-1287.3358304, 3035.0264)
    )
    assert var_24 == 0
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_24, credits=-624, has_violation=set())


def test_18():
    var_28 = 3.8
    var_34 = calc_.scholarship(gpa_val=var_28, credits=var_28, has_violation=[])
    assert var_34 == 50


def test_19():
    with pytest.raises(ValueError):
        calc_.total_score(att=3.4, lab=False, quiz1=-3062.93, quiz2=b"9", exam=set())


def test_20():
    var_28 = 3.936007176534453
    var_71 = calc_.total_score(
        att=True, lab=var_28, quiz1=var_28, quiz2=var_28, exam=var_28
    )
    assert var_71 == pytest.approx(16.74402870613781, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_28, lab=False, quiz1=True, quiz2=var_71, exam=var_71)


def test_21():
    var_28 = 2.786306115797994
    with pytest.raises(ValueError):
        calc_.total_score(att=var_28, lab=var_28, quiz1=var_28, quiz2=True, exam=-67.28)


def test_22():
    var_28 = 4.0
    var_85 = calc_.scholarship(gpa_val=var_28, credits=420.95, has_violation=False)
    assert var_85 == 100


def test_23():
    var_0 = calc_.scholarship(gpa_val=True, credits=910.21, has_violation=())
    assert var_0 == 0
    var_24 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=var_0)
    assert var_24 == 0
    var_25 = calc_.total_score(
        att=var_24, lab=var_0, quiz1=var_0, quiz2=var_24, exam=var_0
    )
    assert var_25 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_24, lab=var_25, quiz1=var_25, quiz2=-388, exam=None)


@pytest.mark.xfail(strict=True)
def test_24():
    var_28 = 4.0
    var_153 = calc_.scholarship(gpa_val=var_28, credits=12, has_violation=None)
    assert var_153 == 70
    calc_.gpa(scores=var_28)
