cost = int(input("Стоймость заказа ?"))
expectation = int(input("Сколько часов прошло с момента заказа ?"))
expensive = 10000
long_wait = 24
if cost >= expensive or expectation >= long_wait:
    print("Срочный заказ")
else:
    print("Обычный заказ")