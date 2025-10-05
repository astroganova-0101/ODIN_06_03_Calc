import calculator_logic as c
import pytest


def test_add():
    assert c.add(10, 5) == 15
    assert c.add(-1, 1) == 0
    assert c.add(-2, -2) == -4

    with pytest.raises(TypeError):
        c.add('text', 5)

    with pytest.raises(TypeError):
        c.add(4, 'text')


def test_subtruct():
    assert c.subtruct(10, 5) == 5
    assert c.subtruct(-1, 1) == -2
    assert c.subtruct(-2, -3) == 1


def test_multiply():
    assert c.multiply(10, 5) == 50
    assert c.multiply(-1, 1) == -1
    assert c.multiply(-2, -2) == 4
    assert c.multiply(-2, 0) == 0


def test_divide():
    assert c.divide(10, 5) == 2
    assert c.divide(-1, 1) == -1
    assert c.divide(-2, -2) == 1
    assert c.divide(0, -2) == 0

    with pytest.raises(TypeError):
        c.divide('text', 5)

    with pytest.raises(TypeError):
        c.divide(4, 'text')

    with pytest.raises(ZeroDivisionError):
        c.divide(-2, 0)

def test_square():
    assert c.square(10) == 100
    assert c.square(-2) == 4
    assert c.square(0) == 0


test_add()
test_subtruct()
test_multiply()
test_divide()
test_square()
print('Тесты пройдены успешно')
