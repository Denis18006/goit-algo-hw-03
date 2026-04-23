#завдання 1

from datetime import datetime

def get_days_from_today(date):
    try:
        input_date = datetime.strptime(date, "%Y-%m-%d").date()
        today = datetime.today().date()
        return (today - input_date).days
    except ValueError:
        return "Невірний формат дати. Використовуйте YYYY-MM-DD"

user_date = input("Введіть дату у форматі YYYY-MM-DD: ")

print(get_days_from_today(user_date))
 
print("test")
