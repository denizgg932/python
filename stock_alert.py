balance = int(input("Укажите сколько товара на остатках "))
sale = int(input("Укажите количество продаж за день "))
LOW_STOCK = 5
MEDIUM_STOCK = 10
HIGH_SALES = 20
if balance <= LOW_STOCK or (balance <= MEDIUM_STOCK and sale >= HIGH_SALES):
    print("Срочное пополнение !")
else:
    print("Пополнение не требуется !")
