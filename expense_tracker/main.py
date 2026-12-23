from expense import Expense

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


def show_expense():
    if len(expenses) == 0:
        print("Список расходов пуст")
    else:
        for expense in expenses:
            print(expense.name, expense.cost, expense.category)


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
        break
    elif choice == "4":
        break
    else:
        print("Нет такого пункта")
