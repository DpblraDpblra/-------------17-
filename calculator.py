def calculate_average(numbers):
    '''
    Inputs : list of numbers: list
    Outputs: scalar value - average for numbers: list 
    Note: 
        if list is empty return -> 0.0
        if list not only numeris -> TypeError('Коллекция содержит не числовые значения!')
    '''

    for item in numbers:
        if not isinstance(item, (int,float)):
            raise TypeError('Коллекция содержит не числовые значения!')

    if not numbers:
        return 0.0
    return sum(numbers) / len(numbers)
