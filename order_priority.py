money = int(input("Какая стоймость товара?"))
if money < 0:
    print("Вы ввели отрицательное значение цены!")
else:
    if money >= 5000:
        print("Высокий приоритет!")
    elif money >= 1000: 
        print("Средний приоритет!")
    else:
        print("Низкий приорите!")