name  = input("Введіть ім'я ")
full_purchase_amount = float(input("Введіть сумму вашої покупки "))
salle = 0
purchase_amount_with_salle = full_purchase_amount
if purchase_amount_with_salle >=0 and purchase_amount_with_salle < 500:
    print(name, "Ваша сумма: ",full_purchase_amount,"\nСума вашої знижки:", salle)
    print("Сумма до сплати:", purchase_amount_with_salle)


elif purchase_amount_with_salle >= 500 and purchase_amount_with_salle <1000:
    salle = purchase_amount_with_salle* 0.05
    purchase_amount_with_salle = purchase_amount_with_salle - salle
    print(name, "Ваша сумма: ",full_purchase_amount,"\nСума вашої знижки:", salle,"\nСумма до сплати:", purchase_amount_with_salle)


else:
    salle = purchase_amount_with_salle* 0.1
    purchase_amount_with_salle = purchase_amount_with_salle - salle
    print(name, "Ваша сумма: ",full_purchase_amount,"\nСума вашої знижки:", salle,"\nСумма до сплати:", purchase_amount_with_salle)
