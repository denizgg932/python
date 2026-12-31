# 🧠 Шпаргалка по Python (CHEATSHEET)

## 1. Ввод, вывод, переменные
```python
name = input("Как тебя зовут? ")  # input (ввод) — всегда возвращает строку (str)
age = int(input("Сколько лет? ")) # int (интеджер) — превращает текст в целое число
print(f"Привет, {name}! Тебе {age} лет.") # f-строка для вставки переменных


if hours > 8:        # если (if)
    print("Переработка")
elif hours == 8:     # иначе если (elif)
    print("Ровно норма")
else:                # иначе (else)
    print("Мало часов")


    # Бесконечный цикл с выходом (while — пока)
while True:
    choice = input("Введи 1 или 2: ")
    if choice == "2":
        break  # break (брейк) — прервать цикл

# Перебор словаря (for — для каждого)
for hero, wins in heroes.items():  # .items() (айтемс) — элементы словаря
    print(f"Герой {hero}: {wins} побед")


# Список (list) — по индексам
my_shift = ["Машина 1", "Машина 2"]
my_shift.append("Машина 3")  # append (эппенд) — добавить в конец
my_shift.remove("Машина 2")  # remove (римув) — удалить по значению

# Словарь (dict) — ключ: значение
budget = {"Еда": 0, "Транспорт": 0}
if "Еда" in budget:          # in (ин) — проверить наличие ключа
    budget["Еда"] += 500     # += (плюс равно) — прибавить к значению
else:
    budget["Кафе"] = 100     # создать новый ключ


def add_win(hero):           # def (дэф) — создать функцию
    if hero in heroes:
        heroes[hero] += 1
        print("Ещё одна победа!")
    else:
        heroes[hero] = 1
    save_data()              # вызов функции со скобками!



import json  # json (джейсон) — библиотека для работы с файлами данных

# СОХРАНЕНИЕ: "w" (write — запись), перезаписывает файл целиком!
def save_data():
    with open("saves.json", "w", encoding="utf-8") as file:
        json.dump(heroes, file, ensure_ascii=False, indent=4)  # dump (дамп) — записать

# ЗАГРУЗКА: "r" (read — чтение)
def load_data():
    global heroes  # global (глобал) — менять главную переменную снаружи функции
    try:
        with open("saves.json", "r", encoding="utf-8") as file:
            heroes = json.load(file)  # load (лоад) — прочитать
    except FileNotFoundError:  # если файла еще нет
        print("Сохранений нет, начинаем с нуля")

# Вызов загрузки перед запуском программы (ОБЯЗАТЕЛЬНО со скобками!)
load_data()