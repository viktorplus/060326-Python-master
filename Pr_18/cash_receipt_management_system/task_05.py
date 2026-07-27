"""Система управления кассовыми чеками

05. Классы SaleReceipt и ReturnReceipt

Доработайте систему чеков:
- создайте 2 дочерних класса
    - SaleReceipt(Receipt) и
    - ReturnReceipt(Receipt)


При создании SaleReceipt
- проверяйте, что сумма положительная

При создании ReturnReceipt
- проверяйте, что сумма отрицательная

В обоих случаях, если сумма нарушает правило, выбрасывается ValueError:
- ValueError("SaleReceipt amount must be positive.")
- ValueError("ReturnReceipt amount must be negative.")

Добавьте метод __str__(), возвращающий строку в формате:
<ReceiptClass> <ID>: +<amount>
<ReceiptClass> <ID>: -<amount>
"""

class Receipt:
    def __init__(self, id, amount):
        self.id = id
        self.amount = amount

    def __str__(self):
        # __str__ — «человеко-читаемое» представление (для print(объект)).
        # self.__class__.__name__ — имя реального класса (SaleReceipt / ReturnReceipt),
        # поэтому дочерние классы получают правильный префикс автоматически.
        # Формат :+ добавляет знак: +1500 для положительных, -300 для отрицательных.
        return f"{self.__class__.__name__} {self.id}: {self.amount:+}"

    def __repr__(self):
        # __repr__ — представление «для разработчика», его использует print(список).
        # Возвращаем то же самое, чтобы чеки красиво печатались внутри [ ... ].
        return self.__str__()


class SaleReceipt(Receipt):
    def __init__(self, id, amount):
        # Чек продажи — сумма обязана быть положительной
        if amount <= 0:
            raise ValueError("SaleReceipt amount must be positive.")
        super().__init__(id, amount)


class ReturnReceipt(Receipt):
    def __init__(self, id, amount):
        # Возвратный чек — сумма обязана быть отрицательной
        if amount >= 0:
            raise ValueError("ReturnReceipt amount must be negative.")
        super().__init__(id, amount)


if __name__ == "__main__":
    receipts = []

    receipts.append(SaleReceipt(1, 1500))
    receipts.append(SaleReceipt(2, 700))
    receipts.append(ReturnReceipt(3, -300))

    print(receipts)

    print("Общий итог:", sum(r.amount for r in receipts))

# [SaleReceipt 1: +1500, SaleReceipt 2: +700, ReturnReceipt 3: -300]
# Общий итог: 1900
