import pytest
from calculatrice import addition, soustraction, multiplication, division

def test_addition():
    assert addition(10, 5) == 15

def test_soustraction():
    assert soustraction(10, 5) == 5

def test_multiplication():
    assert multiplication(10, 5) == 50

def test_division():
    assert division(10, 5) == 2.0

def test_division_par_zero():
    with pytest.raises(ValueError):
        division(10, 0)
