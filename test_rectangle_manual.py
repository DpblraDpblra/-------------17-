# test_rectangle_manual.py — ручной запуск
from rectangle import area, perimeter, is_square

def test_area():
    assert area(5, 3) == 15, "5×3 должно быть 15"
    assert area(2.5, 4) == 10.0, "2.5×4 должно быть 10.0"
    assert area(1, 1) == 1, "1×1 должно быть 1"
    print("test_area пройден")

def test_area_invalid():
    try:
        area(0, 5)
        assert False, "Должно было выбросить исключение"
    except ValueError:
        pass  # ожидаемое поведение
    print("test_area_invalid пройден")

if __name__ == "__main__":
    test_area()
    try: 
        assert False
    except AssertionError as e:
        print('Тест не пройден!', e)

    test_area_invalid()
    print("Все тесты пройдены!")

