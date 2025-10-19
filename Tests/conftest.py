import pytest


@pytest.fixture()
def set_up():
    print('Вход в систему выполнен')
    yield
    # все что после самого теста
    print('Выход из системы')


# @pytest.fixture(scope='module')
# def some():
#     print('Начало')
#     yield
#     # все что после самого теста
#     print('Конец')


@pytest.fixture(scope='function')
def some():
    print('Начало')
    yield
    # все что после самого теста
    print('Конец')