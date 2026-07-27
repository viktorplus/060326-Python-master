"""Система управления кассовыми чеками

03 Добавление чеков

Доработайте Shift, чтобы
- чеки создавались только (!) через смену
    (композиция или агрегация?)

А именно:
- добавьте в Shift метод add_receipt(), который:
    - Создаёт объект Receipt с уникальным ID
        (ID чека уникален только в рамках текущей смены,
         каждая новая смена начинается с чека #1)
    - Сохраняет его внутри текущей смены
    - Если смена закрыта — выбрасывается ValueError:
        - ValueError("Cannot add receipts to a closed shift.")

Проверьте работу метода, создав несколько чеков внутри смены.
"""
# Здесь КОМПОЗИЦИЯ: чек не может существовать без смены —
# он создаётся и живёт только внутри Shift (через add_receipt).
from task_01 import Receipt

class Shift:
    _id_counter = 1

    def __init__(self):
        self.id = Shift._id_counter
        Shift._id_counter += 1

        self.receipts = []
        self.is_open = True

        # Счётчик ID чеков ВНУТРИ этой смены (у каждой смены свой, с 1)
        self._receipt_counter = 1

    def is_closed(self):
        return not self.is_open

    def close(self):
        self.is_open = False

    def get_total(self):
        return sum(receipt.amount for receipt in self.receipts)

    def list_receipts(self):
        print("[" + ", ".join(str(r) for r in self.receipts) + "]")

    def add_receipt(self, amount):
        # Нельзя пробивать чеки в закрытой смене
        if self.is_closed():
            raise ValueError("Cannot add receipts to a closed shift.")

        # Создаём чек с уникальным (в рамках смены) ID
        receipt = Receipt(self._receipt_counter, amount)
        self._receipt_counter += 1

        # Сохраняем чек внутри смены
        self.receipts.append(receipt)
        return receipt


if __name__ == "__main__":
    shift = Shift()
    shift.add_receipt(100)
    shift.add_receipt(200)
    shift.add_receipt(100)
    shift.list_receipts()
    print(shift.get_total())


# [Receipt 1: 100, Receipt 2: 200, Receipt 3: 100]
# 400
