import calculator_logic as c

def test_add():
    assert c.add(10, 5) == 15
    assert c.add(-1, 1) == 0
    assert c.add(-2, -2) == -4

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
    assert c.divide(-2, 0) == 'Ошибка! На ноль делить нельзя'



test_add()
test_subtruct()
test_multiply()
test_divide()
print('Тесты пройдены успешно')
