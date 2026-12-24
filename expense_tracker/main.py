from expense import Expense
from collections import defaultdict

expenses = []


def add_expense():
    name = input("Введите название расхода:")
    while True:
        try:
            cost = float(input("Введите сумму расхода:"))
        except ValueError:
            print("Требуется ввести число")
            continue
        if cost <= 0:
            print("Расход должен быть больше 0")
            continue
        else:
            break
    category = input("Введите категорию расхода:")
    expense = Expense(name, cost, category)
    expenses.append(expense)
    save_to_file()


def show_expense():
    if len(expenses) == 0:
        print("Список расходов пуст")
    else:
        for expense in expenses:
            print(expense.name, expense.cost, expense.category)


def show_expensesum():
    categories = defaultdict(list)
    for expense in expenses:
        categories[expense.category].append(expense.cost)
    category_sum = 0
    for category, costs in categories.items():
        print(category, sum(costs))
        total = sum(costs)
        category_sum += total
    print("Итого: " + str(category_sum))


def save_to_file():
    with open("expenses.txt", "w", encoding="utf-8") as f:
        for expense in expenses:
            line = expense.name + ":" + str(expense.cost) + ":" + expense.category
            f.write(line + "\n")


def load_from_file():
    try:
        with open("expenses.txt", "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                name, cost, category = line.split(":")
                expense = Expense(name, float(cost), category)
                expenses.append(expense)

    except FileNotFoundError:
        pass


load_from_file()
while True:
    print("1. Добавить расход")
    print("2. Показать все расходы")
    print("3. Показать сумму по категориям")
    print("4. Выйти")
    choice = input("Выберите пункт: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        show_expense()
    elif choice == "3":
        show_expensesum()
    elif choice == "4":
        break
    else:
        print("Нет такого пункта")
