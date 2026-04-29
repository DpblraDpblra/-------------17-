import pytest
from rectangle import area, perimeter, is_square


def something():
    print('ЭТО НЕ ТЕСТ')

class TestClass:
    def test_one(self):
        print('ЭТО ТЕСТ 1')
        assert False

def test_area_positive():
    assert area(5, 3) == 15
    assert area(2.5, 4) == 10.0
    assert area(1, 1) == 1

def test_area_zero_negative():
    with pytest.raises(ValueError, match="положительными"):
        area(0, 5)
    with pytest.raises(ValueError, match="положительными"):
        area(-2, 3)
    with pytest.raises(ValueError):
        area(5, -1)

def test_perimeter():
    assert perimeter(5, 3) == 16
    assert perimeter(10, 10) == 40
    assert perimeter(2.5, 4.5) == 14.0

def test_is_square():
    assert is_square(4, 4) is True
    assert is_square(4, 5) is False
