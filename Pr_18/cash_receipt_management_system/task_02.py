"""Система управления кассовыми чеками

02. Класс Shift

Создайте класс Shift, представляющий кассовую смену.
У каждой смены
- свой уникальный ID: _id_counter (нумерация с 1)

Кроме того, у смены есть:
- список чеков
- статус (открыта или закрыта)

Реализуйте методы:
- is_closed() — возвращает закрыта ли смена
- close() — закрывает смену
- get_total() — возвращает сумму всех чеков
- list_receipts() — выводит список чеков через print()
"""

class Shift:
    # Классовый счётчик ID смен: общий для всех объектов Shift.
    # Первая созданная смена получит id = 1.
    _id_counter = 1

    def __init__(self):
        # Присваиваем текущей смене уникальный id и увеличиваем счётчик класса
        self.id = Shift._id_counter
        Shift._id_counter += 1

        # Список чеков этой смены
        self.receipts = []

        # Статус смены: True — открыта, False — закрыта
        self.is_open = True

    def is_closed(self):
        # Смена закрыта, если она НЕ открыта
        return not self.is_open

    def close(self):
        # Закрываем смену
        self.is_open = False

    def get_total(self):
        # Сумма всех чеков смены
        return sum(receipt.amount for receipt in self.receipts)

    def list_receipts(self):
        # Выводим список чеков через print() в формате [чек, чек, ...].
        # Используем str(r) для каждого чека, чтобы применился __str__.
        print("[" + ", ".join(str(r) for r in self.receipts) + "]")
