
def is_valid_wh(width, height):
    if width <= 0 or height <= 0:
        raise ValueError("Стороны должны быть положительными")    

def area(width, height):
    """Площадь прямоугольника."""
    is_valid_wh(width, height)
    return width * height

def perimeter(width, height):
    """Периметр прямоугольника."""
    is_valid_wh(width, height)
    return 2 * (width + height)

def is_square(width, height):
    """Является ли прямоугольник квадратом."""
    return width == height
