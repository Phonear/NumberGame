from random import randint

def maingame():
    
    rn = randint(1, 20)
    print('Я загадал число от 1 до 20.')
    while True:
        un = int(input('Попробуй угадать это число: '))
        if un == rn:
            print('Молодец. Ты угадал число ', rn)
            return
        elif un < 1 or un > 20:
            print('Я загадывал число от 1 до 20.')
        elif un < rn:
            print('Моё число больше твоего')
        elif un > rn:
            print('Моё число меньше твоего')
maingame()