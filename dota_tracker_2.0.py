import json
heroes = {
    "Invoker" : 0,
}
def save_data():
    with open("saves.json", "w", encoding="utf-8") as file:
        json.dump(heroes, file, ensure_ascii=False, indent=4)
    print("Данные сохранены! ")
def load_data():
    global heroes
    try:
        with open("saves.json", "r", encoding="utf-8") as file:
            heroes = json.load(file)
        print("Данные загружены! ")
    except FileNotFoundError:
        print("Сохранений пока нет,придётся начать с нуля ")
def add_win(hero):
    if hero in heroes:
        heroes[hero] += 1
        print("Ещё одна победа! ")
    else:
        heroes[hero] = 1
        print("О,ты попробовал что-то новенькое")
    save_data()
load_data()
while True:
    print("1. Указать имя героя на котором победил ")
    print("2. Показать мою статистику ")
    print("3. Выход ")
    choice = input("Выбери категорию! ")
    if choice == ("1"):
        hero = input("Введите имя героя ")
        add_win(hero)
    elif choice == ("2"):
        for hero,wins in heroes.items():
            print(f"Герой {hero} | {wins} побед")

    elif choice == ("3"):
        break