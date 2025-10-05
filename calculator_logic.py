def add(a, b):
    return a + b

def subtruct(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b != 0:
        return a / b
    else:
        raise ZeroDivisionError
        # return 'Ошибка! На ноль делить нельзя'

def square(a):
    return a ** 2