from random import randint

rn = randint(1, 10)
print('Я загадал число от 1 до 10.')
un = int(input('Попробуй угадать это число: '))
if rn == un:
    print('Молодец, садись, 5')
    print('Ты угадал моё число:1', rn)
else: 
    print('Плохо, садись, 2')
    print('Я загадывал число:', rn)
