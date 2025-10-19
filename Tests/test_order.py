import pytest

@pytest.mark.run(order=2)
def test_method1():
    print('Метод1')

@pytest.mark.run(order=1)
def test_method2():
    print('Метод2')

@pytest.mark.run(order=3)
def test_method3():
    print('Метод3')

@pytest.mark.run(order=4)
def test_method4():
    print('Метод4')

@pytest.mark.run(order=5)
def test_method5():
    print('Метод5')

@pytest.mark.run(order=6)
def test_method6():
    print('Метод6')
