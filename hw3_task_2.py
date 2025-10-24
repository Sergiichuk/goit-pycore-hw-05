import re

def generator_numbers(text: str):

    matches = re.findall(r"\d+\.\d+", text) # знаходимо всі числа з плаваючою крапкою
    for num in matches:
        yield float(num) # повертаемо кожне число як float

def sum_profit(text: str, func):  # Обчислюємо загальну суму чисел, знайдених у тексті
    return sum(func(text))


text = (
    "Загальний дохід працівника складається з декількох частин: "
    "1000.01 як основний дохід, доповнений додатковими надходженнями "
    "27.45 і 324.00 доларів." )

total_income = sum_profit(text, generator_numbers)
print(f"Загальний дохід: {total_income:.2f}")