from random import randint
from time import sleep
def recomendation_car(money):
    if money < 10000:
        return 'Посмотреть поддержанные вариант'
    elif money>=10000 and money<20000:
        return 'Средний класс'
    elif money>=20000 and money<50000:
        return 'Бизнес класс'
    elif money>=50000:
        return 'Премиум класс'

def lottery():
    number = randint(1, 100)
    print('Идет генерация')
    sleep(2)
    if number % 50 == 0:
        return 'Главный приз'
    elif number % 10 == 0:
        return 'Средний приз'
    elif number % 5 == 0:
        return 'Утешительный приз'
    else:
        return 'Не получилось, не фартануло'