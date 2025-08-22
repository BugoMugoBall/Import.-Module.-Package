import datetime

def get_employees():
    """
    Эта функция должна получать список сотрудников, но пока просто выводит сообщение
    и текущую дату.
    """
    current_date = datetime.date.today()
    print(f"[{current_date}] Вызов функции get_employees.")
    # Здесь мог бы быть код для получения данных из БД
    return ["Иван Иванов", "Петр Петров"] # Вернем что-то для имитации