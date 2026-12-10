products = input("Введите название продуктов").lower().split()
while True:
    product_search = input("Введите название продуктов которые нужно найти ").lower()
    if product_search == "выход":
        break
    elif product_search in products:
        print("Товар найден!")
    else:
        print("Товар не найден!")