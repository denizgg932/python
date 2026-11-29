total = 0
bonus = 500
for day in range(1,4):
    hours = int(input("Сколько часов ты сегодня работал? "))
    rate = int(input("Какая ставка в час? "))
    day_cash = hours * rate
    print(f"День {day} ты заработал {day_cash} рубелей! ")
    if day_cash >= 10000:
        day_cash = day_cash + bonus
        print(f"Ты отлично поработал и вот твоя надбавка в {bonus} рублей")
    else:
        print("Сегодня ты без премии")


    total = total + day_cash
print(f"Итого за 3 дня ты заработал {total} рублей! ") 
    