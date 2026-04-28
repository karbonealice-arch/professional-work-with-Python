from datetime import datetime
from application.salary import *
from application.db.people import *


if __name__ == '__main__':
    now = datetime.now()
    print(f"Текущая дата: {now.strftime('%d.%m.%Y %H:%M:%S')}")

    calculate_salary()
    get_employees()