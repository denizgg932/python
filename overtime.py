hours = int(input("Сколько часов за смену ты сегодня отработал? "))
rate = int(input("Какая у тебя ставка за час работы? "))
k = 1.5
norm = 8
if hours < 0:
    print("Вы ввели отрицательное значение часов за смену!")
else:
    if hours > norm:
        overtime = hours - norm 
        pay = (overtime * k * rate) + (norm * rate)
        print(f"Отлично поработал, твоя оплата за сегодня {pay} рублей")
    else:
        pay = hours * rate
        print(f"Сегодня ты отработал не достаточно часов, твоя оплата за сегодня {pay} рублей ")
