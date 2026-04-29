# Что импортируем?
import pytest
from calculator import calculate_average

# Как можем проверить задачу?
def test_empty():
    assert calculate_average([]) == 0.0 and isinstance(calculate_average([]), float) 
    assert calculate_average(()) == 0.0
    assert calculate_average(set([])) == 0.0

def test_not_numeric():

    with pytest.raises(TypeError, match='Коллекция содержит не числовые значения!'):
        calculate_average([1,2,3,4,5,'6'])
    
    with pytest.raises(TypeError):
        calculate_average('kasjdfihaghaifgan', match='Коллекция содержит не числовые значения!')

def test_int():
    assert calculate_average([1 for _ in range(100000)]) == 1

def test_float():
    assert calculate_average([3,3,3,3,4]) == 3.2
