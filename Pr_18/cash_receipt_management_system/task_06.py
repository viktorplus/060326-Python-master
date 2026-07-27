"""Система управления кассовыми чеками

06. Обновление Shift для работы с подклассами чеков

Измените следующие методы в класс Shift:

- Метод add_receipt(amount):
    - должен создавать объекты класса SaleReceipt (вместо Receipt)

- Метод add_return(original_id, return_amount)
    - должен создавать объекты класса ReturnReceipt  (вместо Receipt)

Доработайте уже существующие методы:
- list_receipts(receipt_type=None), который возвращает список всех чеков:
    - Если receipt_type=None — список всех чеков
    - Если receipt_type="sale" — только чеки продаж (SaleReceipt)
    - Если receipt_type="return" — только возвраты (ReturnReceipt)

- get_total(receipt_type=None) который возвращает сумму:
    - Всех чеков, если receipt_type=None
    - Только продаж, если receipt_type="sale"
    - Только возвратов, если receipt_type="return"
"""

from task_05 import Receipt, SaleReceipt, ReturnReceipt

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

    def _filter(self, receipt_type=None):
        # Вспомогательный метод: возвращает список чеков нужного типа.
        # None — все чеки, "sale" — только SaleReceipt, "return" — только ReturnReceipt.
        if receipt_type == "sale":
            return [r for r in self.receipts if isinstance(r, SaleReceipt)]
        if receipt_type == "return":
            return [r for r in self.receipts if isinstance(r, ReturnReceipt)]
        return self.receipts

    def get_total(self, receipt_type=None):
        # Сумма чеков выбранного типа
        return sum(r.amount for r in self._filter(receipt_type))

    def list_receipts(self, receipt_type=None):
        # Печатаем отфильтрованный список чеков в формате [чек, чек, ...]
        receipts = self._filter(receipt_type)
        # SaleReceipt/ReturnReceipt из task_05 имеют __repr__, поэтому
        # print(list) сам выведет [SaleReceipt 1: +100, ...]
        print(receipts)
        return receipts

    def add_receipt(self, amount):
        # Теперь создаём именно SaleReceipt (чек продажи, сумма > 0)
        if self.is_closed():
            raise ValueError("Cannot add receipts to a closed shift.")
        receipt = SaleReceipt(self._receipt_counter, amount)
        self._receipt_counter += 1
        self.receipts.append(receipt)
        return receipt

    def add_return(self, source_shift, original_id, return_amount):
        # 1. Ищем исходный чек в переданной смене
        original = None
        for receipt in source_shift.receipts:
            if receipt.id == original_id:
                original = receipt
                break

        if original is None:
            raise ValueError("Original receipt not found.")

        # 2. Сумма возврата не должна превышать сумму исходного чека
        if return_amount > original.amount:
            raise ValueError("Return amount exceeds original.")

        # 3. Создаём именно ReturnReceipt с ОТРИЦАТЕЛЬНОЙ суммой
        return_receipt = ReturnReceipt(self._receipt_counter, -return_amount)
        self._receipt_counter += 1

        # 4. Добавляем возврат в текущую смену
        self.receipts.append(return_receipt)
        return return_receipt
