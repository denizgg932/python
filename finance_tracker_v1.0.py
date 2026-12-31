budget = {
    "Аренда" : 0,
    "Еда" : 0,
    "Транспорт" : 0,
    "Кафе" : 0,
    "Развлечения" : 0,
    "Сбережения" : 0,
    "Одежда" : 0,
    "Здоровье" : 0,
}
def add_expensive(category, amount):
    if category in budget:
        budget[category]+= amount
        print("Расход добавлен! ")
    else:
        print("Такой категории не существует! ")
    while True:
        print("1. Добавить расход ")
        print("2. Показать статистику ")
        print("3. Выход ")
        choice = input("Выберите пункт: ")
        if choice == "1":
            category = input("Введите категория ")
            amount = int(input("Введите сумму в рублях "))   
            add_expensive(category, amount)
        elif choice == "2":
            print(budget)
        elif choice == "3":
            break