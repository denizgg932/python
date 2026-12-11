warehouse = []
def add_item(item):
    warehouse.append(item)
    print(f"Товар {item} добавлен!")
def remove_item(item):
    if item in warehouse:
        warehouse.remove(item)
        print(f"Товар {item} удалён!")
    else:
        print(f"Товар {item} не найден!")
def show_item():
    print(warehouse)
while True:
    print("1. Добавить товар")
    print("2. Удалить товар")
    print("3. Показать все товары")
    print("4. Выход")

    choice = input("Выберите действие (1-4): ")

    if choice == "1":
        product = input("Введите название товара ")
        add_item(product)
    elif choice == "2":
        product_delete = input("Введите название товара ")
        remove_item(product_delete)
    elif choice == "3":
        show_item()
    elif choice == "4":
        print("Выход")
        break