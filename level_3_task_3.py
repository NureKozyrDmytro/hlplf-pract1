# Створіть клас "Калькулятор" з методами для додавання, віднімання, множення та ділення.
# Виведіть результат обчислень для певного прикладу.

class Calculator:
    def __init__(self):
        self.result = 0

    def add(self, number):
        self.result += number
        return self.result

    def subtract(self, number):
        self.result -= number
        return self.result

    def multiply(self, number):
        self.result *= number
        return self.result

    def divide(self, number):
        if number == 0:
            return "Помилка: ділення на нуль"
        self.result /= number
        return self.result

    def show_result(self):
        return self.result


calculator = Calculator()

print("Початковий результат:", calculator.show_result())

print("Додаємо 1:", calculator.add(1))
print("Додаємо 2:", calculator.add(2))
print("Множимо результат на 4:", calculator.multiply(4))
print("Віднімаємо 5:", calculator.subtract(5))
print("Ділимо результат на 7:", calculator.divide(7))

print("Кінцевий результат:", calculator.show_result())