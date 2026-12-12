budget = {
    "Аренда" : 0,
    "Еда" : 0,
    "Транспорт" : 0,
    "Развлечения" : 0,
    "Здоровье" : 0,
    "Сбережения" : 0,
    "Одежда" : 0,
}
def add_expensive(category,amount):
    if category in budget:
        budget[category] =+ amount
        print("Расход добавлен")
    else:
        print("Такой категории не существует")
while True:
    print("1. Добавить расход ")
    print("2. Показать статистику ")
    print("3. Выход ")
    choice = input("Выберите строчку ")
    if choice == ("1"):
        category = input("Выберите категорию ")
        amount = int(input("Укажите расход в рублях "))
        add_expensive(category, amount)
    elif choice == ("2"):
        print(budget)
    elif choice == ("3"):
        break