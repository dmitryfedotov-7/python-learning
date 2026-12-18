def average(nums):
    if len(nums) == 0:
        return 0
    return sum(nums) / len(nums)


def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None


def read_file(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print("Файл не найден")
        return ""
