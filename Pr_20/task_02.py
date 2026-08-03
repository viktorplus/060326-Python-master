""" 02 Выбор департамента по номеру

Модифицируйте предыдущую программу так, чтобы пользователь выбирал департамент по номеру из списка,
а не вручную вводил его название.
После выбора выведите название департамента и продолжите выполнение.

Пример вывода:
Enter department number: 2
You choose: Marketing
1. Michael Hartstein — Marketing Manager — 13000.00
2. Pat Fay — Marketing Representative — 6000.00
"""

import mysql.connector
from local_settings import dbconfig

dbconfig['database'] = 'hr'

pass