from random import randint

rn = randint(1, 10)
print('Я загадал число от 1 до 10.')
un = int(input('Попробуй угадать это число: '))
if un != rn:
    if 1 < un < 10: 
       print('я загадывал число от 1 до 10.')    
    else: 
       print('ты не угадал. Я загадал: ', rn)
else:
   print('Молодец. Ты угадал!')

