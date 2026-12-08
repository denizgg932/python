products = input("Введите названия товаров: ") .split()
search = input("Какой товар найти? ")
if search in products:
    print("Товар найден !")
else:
    print("Товар не найден !")