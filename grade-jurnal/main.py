from student import Student

students = {}


def add_student():
    name = input("Введите имя студента: ")
    if name in students:
        print("Такой студент уже есть в базе")
    else:
        student = Student(name)
        students[name] = student
        print("Студент добавлен")

def add_grade():
    name = input("Введите имя студента: ")
    if name in students:
        while True:
            try:
                grade = int(input("Введите оценку(1-5): "))
            except ValueError:
                print("Требуется ввести число")
                continue

            if 1<=grade<=5:
                students[name].add_grade(grade)
                save_to_file()
                break
            else:
                print("Оценка должна быть от 1 до 5")
    else:
        print("Такого студента нет")

def show_all():
    if len(students) == 0:
        print("Список студентов пуст")
    else:
        for name, student in students.items():
            print(name, student.average())

def save_to_file():
    with open("studentsandgrades.txt", "w", encoding="utf-8") as f:
        for name, student in students.items():
            grades_text = ",".join([str(g) for g in student.grades])
            line = name + ":" + grades_text
            f.write(line + "\n")

while True:
    print("1. Добавить студента")
    print("2. Добавить оценку")
    print("3. Показать всех")
    print("4. Выйти")
    choice = input("Выберите пункт: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        add_grade()
    elif choice == "3":
        show_all()
    elif choice == "4":
        break
    else:
        print("Нет такого пункта")