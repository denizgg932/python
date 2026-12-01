product = int(input("Сколько товара сейчас в ячейке?"))
if product < 0 :
    print("Вы ввели отрицательное значение! ")
else:
    if product > 20:
        print("Много товара")
    elif product >= 10:
        print("Достаточное товара")
    else:
        print("Нужно заказать товар")