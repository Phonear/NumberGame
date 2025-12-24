from random import randint

rn = randint(1, 20)
print('Я загадал число от 1 до 20.')
while True:
   un = int(input('Попробуй угадать это число: '))
   if un == rn:
      print('Молодец. Ты угадал число ', rn)
      break
   elif un < 1 or un > 20:
      print('Я загадывал число от 1 до 20.')
   elif un < rn: # подсказки
      print('Моё число больше твоего')
   elif un > rn:
      print('Моё число меньше твоего')
   else:
      print("Ты не угадал. Я загадывал другое число")
