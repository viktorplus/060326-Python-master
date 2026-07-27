""" Система управления кассовыми чеками

01. Класс Receipt
Создайте класс Receipt, представляющий чек.
Каждый чек должен иметь ID и сумму.
Метод __str__() должен возвращать строку формата:
Receipt <ID>: <amount>
"""
class Receipt:
    def __init__(self, id, amount):
        # id  — номер чека
        # amount — сумма чека
        self.id = id
        self.amount = amount

    def __str__(self):
        # Строковое представление чека для print()
        return f"Receipt {self.id}: {self.amount}"


if __name__ == "__main__":
    receipt = Receipt(1, 100)
    print(receipt)

    # Receipt 1: 100
