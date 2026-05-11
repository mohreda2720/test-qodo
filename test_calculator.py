# test_calculator.py

from calculator import Calculator
import pytest

calc = Calculator()

def test_add():
    assert calc.add(2, 3) == 5

def test_subtract():
    assert calc.subtract(10, 4) == 6

def test_multiply():
    assert calc.multiply(3, 5) == 15

def test_divide():
    assert calc.divide(10, 2) == 5

def test_divide_by_zero():
    with pytest.raises(ValueError):
        calc.divide(5, 0)

def test_is_even():
    assert calc.is_even(4) is True
    assert calc.is_even(5) is False