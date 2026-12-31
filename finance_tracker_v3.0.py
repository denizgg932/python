import json
budget = {
    "Аренда" : 0,
    "Еда" : 0,
    "Транспорт" : 0,
    "Развлечения" : 0,
    "Здоровье" : 0,
    "Сбережения" : 0,
    "Одежда" : 0,
}
def save_data_finance():
    with open("saves_finance.json", "w", encoding="utf-8") as file:
        json.dump(budget, file, ensure_ascii=False, indent=4)
    print("Данные успешно сохранены!")
def load_data_finance():
    global budget
    try:
        with open("saves_finance.json", "r", encoding="utf-8") as file:
            budget = json.load(file)
    except FileNotFoundError:
        print("Сохранений пока нет,начнем расчитывать бюджет с нуля!")
def add_expensive(category,amount):
    if category in budget:
        budget[category] += amount
        print("Расход добавлен")
    else:
        print("Такой категории не существует")
    save_data_finance()
load_data_finance()
while True:
    print("1. Добавить расход ")
    print("2. Показать статистику ")
    print("3. Выход ")
    choice = input("Выберите строчку ")
    if choice == ("1"):
        categories = list(budget.keys())
        for number, name in enumerate(categories, start=1):
            print(f"{number}.{name}")
        try:   
            cat_number = int(input("Введите номер категории: "))
            if 1 <= cat_number <= len(categories):
                category = categories[cat_number - 1]
                amount = int(input("Укажите расход в рублях "))
                add_expensive(category, amount)
            else:
                print("Нет такой категории")
        except ValueError:
            print("Ошибка, нужно ввести число!")
    elif choice == ("2"):
        for category, amount in budget.items():
            print(f"{category} | {amount} руб.")
    elif choice == ("3"):
        break