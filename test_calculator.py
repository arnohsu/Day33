# Day33/test_calculator.py
import pytest
from calculator import add, subtract, multiply, divide

# ✅ 使用 parametrize 進行多組測試
@pytest.mark.parametrize("a,b,expected", [
    (1, 2, 3),
    (0, 0, 0),
    (-1, -1, -2),
])
def test_add(a, b, expected):
    assert add(a, b) == expected

@pytest.mark.parametrize("a,b,expected", [
    (5, 3, 2),
    (10, 4, 6),
    (0, 5, -5),
])
def test_subtract(a, b, expected):
    assert subtract(a, b) == expected

@pytest.mark.parametrize("a,b,expected", [
    (2, 3, 6),
    (1, 10, 10),
    (0, 99, 0),
])
def test_multiply(a, b, expected):
    assert multiply(a, b) == expected

def test_divide_normal():
    assert divide(10, 2) == 5

def test_divide_by_zero():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(10, 0)
