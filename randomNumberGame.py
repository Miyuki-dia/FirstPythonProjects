import random
for i in range(5):
 computer_number = random.randint(1,50)
 user_number = int(input("Введіть своє число:"))

 if user_number>=1 and user_number<=50:
  if user_number > computer_number:
   print("Ваше число більше! Ви виграли!", "\nЧисло ком'ютера: ", computer_number,"\nВаше число: ", user_number)

  elif user_number< computer_number:
   print("Ваше число менше! Ви програли!", "\nЧисло ком'ютера: ", computer_number,"\nВаше число: ", user_number)

  else:
   print("Ваше число рівне числу ком'ютера! Нічия!", "\nЧисло ком'ютера: ", computer_number,"\nВаше число: ", user_number)
 else:
  print("Помилка! Введіть корректне число від 1 до 50!")

