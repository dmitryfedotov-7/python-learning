import tools

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.height * self.width


class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance

    def deposit(self, n):
        self.balance += n

    def withdraw(self, n):
        if self.balance - n < 0:
            print("Недостаточно средств")
        else:
            self.balance -= n


class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []

    def add_grade(self, grade):
        self.grades.append(grade)

    def average(self):
        return tools.average(self.grades)
