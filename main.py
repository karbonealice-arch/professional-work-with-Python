from datetime import datetime
from application.salary import calculate_salary
from application.db.people import get_employees
import requests

if __name__ == '__main__':
    now = datetime.now()
    print(f"Текущая дата: {now.strftime('%d.%m.%Y %H:%M:%S')}")

    calculate_salary()
    get_employees()

    response = requests.get('https://netology.ru')
    print(f"Пример использования библиотеки requests. Статус ответа от netology: {response.status_code}")