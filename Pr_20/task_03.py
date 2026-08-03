""" 03 Пустой департамент
Добавьте в программу проверку: если в выбранном департаменте нет сотрудников, вместо списка сотрудников выведите сообщение:
No employees found in this department.
Пример вывода:
Enter department number: 27
You selected: Payroll
No employees found in Payroll department.
"""

import mysql.connector
from local_settings import dbconfig

dbconfig['database'] = 'hr'


pass