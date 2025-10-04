from functional_bot import *
name = input('Как вас зовут?')
print(f'''
    Добро пожаловать {name}! Я умею делать следующее
    1 - рекомендовать машину
    2 - лотерея
    0 - выход из цикла
''')

operation = input('Что делаем?')
while True:
    if operation == '1':
        money = int(input('Введите ваш бюджет'))
        print('Ваша рекомендация:', recomendation_car(money))
    elif operation == '2':
        prize = lottery()
        if prize!='Не получилось, не фартануло':
            print("Ваш приз:", prize)
        else:
            print(prize)
    elif operation == '0':
        print(f'До свидания {name}')
        break
    else:
        print('Такой операции нет')
    operation = input('Что делаем?')

