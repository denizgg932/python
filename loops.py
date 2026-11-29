total = 0
for day in range(1,6):
    hours = int(input("Сколько часов? "))
    rate = int(input("Ставка? "))
    day_cash = hours * rate 
    print (f"День {day} Ты заработал {day_cash} рублей!")
    total = total + day_cash
print (f"Итого за неделю {total} рублей")