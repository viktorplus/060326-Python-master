"""Система управления кассовыми чеками

04. Возврат по чеку

Доработайте Shift:

Добавьте метод add_return(shift, original_id, return_amount), где:
- shift: объект смены, в которой была покупка,
- original_id: ID исходного чека
- return_amount: сумму возврата

Метод проверяет,
- что в переданной смене существует чек с таким ID,
- в противном случае выбрасывается исключение:
    - ValueError("Original receipt not found.")

- что сумма возврата не превышает сумму этого чека
- в противном случае выбрасывается исключение:
    ValueError("Return amount exceeds original.")


Метод создаёт
- новый чек с отрицательной (!!!) суммой и

Метод добавляет
- этот созданные возвратный чек в текущую смену, как и обычные чеки
"""
from __future__ import annotations
from task_01 import Receipt

class Shift:
    _id_counter = 1

    def __init__(self):
        self.id = Shift._id_counter
        Shift._id_counter += 1

        self.receipts = []
        self.is_open = True
        self._receipt_counter = 1

    def is_closed(self):
        return not self.is_open

    def close(self):
        self.is_open = False

    def get_total(self):
        return sum(receipt.amount for receipt in self.receipts)

    def list_receipts(self):
        # Здесь по образцу вывода печатаем каждый чек на отдельной строке
        for receipt in self.receipts:
            print(receipt)

    def add_receipt(self, amount):
        if self.is_closed():
            raise ValueError("Cannot add receipts to a closed shift.")
        receipt = Receipt(self._receipt_counter, amount)
        self._receipt_counter += 1
        self.receipts.append(receipt)
        return receipt

    def add_return(self, source_shift: Shift, original_id, return_amount):
        # 1. Ищем исходный чек в переданной смене по его ID
        original = None
        for receipt in source_shift.receipts:
            if receipt.id == original_id:
                original = receipt
                break

        # Если чек не найден — ошибка
        if original is None:
            raise ValueError("Original receipt not found.")

        # 2. Сумма возврата не должна превышать сумму исходного чека
        if return_amount > original.amount:
            raise ValueError("Return amount exceeds original.")

        # 3. Создаём возвратный чек с ОТРИЦАТЕЛЬНОЙ суммой
        #    ID — уникальный в рамках ТЕКУЩЕЙ смены (self)
        return_receipt = Receipt(self._receipt_counter, -return_amount)
        self._receipt_counter += 1

        # 4. Добавляем возвратный чек в текущую смену
        self.receipts.append(return_receipt)
        return return_receipt


if __name__ == "__main__":
    shift1 = Shift()

    shift1.add_receipt(1000)
    shift1.add_receipt(2500)
    shift1.add_receipt(700)

    print("Смена #", shift1.id)
    print("Сумма:", shift1.get_total())

    shift1.close()

    shift2 = Shift()
    shift2.add_return(shift1, 2, 500)

    print("\nСмена #", shift2.id)
    shift2.list_receipts()
    print("Сумма:", shift2.get_total())


# Смена # 1
# Сумма: 4200
#
# Смена # 2
# Receipt 1: -500
# Сумма: -500
