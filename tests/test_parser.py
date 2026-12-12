from parser import read_cnf


def test_variable_too_big():
    assert read_cnf("tests/bad_files/too_big.cnf") is None


def test_three_literals():
    assert read_cnf("tests/bad_files/three.cnf") is None


def test_no_zero():
    assert read_cnf("tests/bad_files/no_zero.cnf") is None
