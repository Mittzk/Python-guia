import pytest
from solucao import celsius_para_fahrenheit, fahrenheit_para_celsius


def test_c_para_f():
    assert celsius_para_fahrenheit(0) == pytest.approx(32)
    assert celsius_para_fahrenheit(100) == pytest.approx(212)
    assert celsius_para_fahrenheit(-40) == pytest.approx(-40)
    assert celsius_para_fahrenheit(36.5) == pytest.approx(97.7)


def test_f_para_c():
    assert fahrenheit_para_celsius(32) == pytest.approx(0)
    assert fahrenheit_para_celsius(212) == pytest.approx(100)
    assert fahrenheit_para_celsius(-40) == pytest.approx(-40)


def test_ida_e_volta():
    assert fahrenheit_para_celsius(celsius_para_fahrenheit(25)) == pytest.approx(25)
