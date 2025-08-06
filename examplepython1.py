name = input("Як тебе звати?")
age = int(input("Який твій вік?"))
if age>=0 and age <=12:
    print(name, age,"- це вік дитини")

elif age>=13 and age<=17:

    print(name,age,"- це вік підлітка")

elif age>=18 and age<=65:
 print(name,age,"- це вік дорослої людини")

else:

    print(name,age,"- це вік пенсіонера")
