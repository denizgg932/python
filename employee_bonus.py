bonus_zero_mistake = 15000
bonus_mistake = 5000
order = int(input("Сколько ты собрал заказов? "))
mistake = int(input("Сколько ошибок у тебя было на сборке?"))
if order < 30:
    print("Слишком мало заказов для премии")
elif mistake <= -1:
    print("Число ошибок не может быть отрицательным")
else:
    if order >= 30 and mistake <= 0:
        print(f"Твоя премия {bonus_zero_mistake} рублей")
    elif order >= 30 and mistake >= 1 and mistake <= 2:
        print(f"Ты допускал ошибки,но твоя премия за сегодня {bonus_mistake} рублей")
    else:
        print("Ты допустил слишком много ошибок,сегодня без премии")
