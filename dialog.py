name = input("Привет!Как тебя зовут? ")
age = input("Сколько тебе лет? ")
timework = int(input("Сколько часов ты сегодня отработал? "))
cash = int(input("Сколько ты получаешь за 1 час работы? "))
zarplata = timework * cash

print(f" {name}! Ты заработал {zarplata} рублей!")