""" 01 Список сотрудников по убыванию зарплаты

Доработайте код, который был на лекции (замените .close() на контекстный менеджер):
https://github.com/ibarbylev/logomashina/blob/master/IT_career_hub/PD_Python/less_41__database/theory_03__mysql-connector-python.py

Выведите список департаментов в формате:
№ Название департамента.

Добавьте возможность вывода списка сотрудников по имени департамента.

Добавьте сортировку сотрудников выбранного департамента по убыванию зарплаты.
Выведите имя, фамилию, должность и зарплату каждого сотрудника, начиная с самого высокооплачиваемого.
Также добавьте нумерацию (не id).

Пример вывода:
Enter department: Marketing
1. Michael Hartstein — Marketing Manager — 13000.00
2. Pat Fay — Marketing Representative — 6000.00
Решение:
"""

import mysql.connector
from local_settings import dbconfig

dbconfig['database'] = 'hr'



pass