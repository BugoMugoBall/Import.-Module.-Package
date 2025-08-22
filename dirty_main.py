try:
    from application.salary import *
    from application.db.people import *
except ImportError as e:
    print(f"Ошибка импорта: {e}. Убедитесь, что структура проекта верна.")
    exit(1)

import datetime

def display_current_date():
    """
    Выводит текущую дату.
    """
    current_date = datetime.date.today()
    print(f"Текущая дата (в dirty_main): {current_date}")

# Основная точка входа в программу
if __name__ == '__main__':
    print("\n--- Запуск программы 'Бухгалтерия' через dirty_main.py ---")

    # Вызываем функции с выводом даты
    display_current_date()
    calculate_salary() # Эта функция теперь доступна напрямую

    display_current_date()
    employees = get_employees() # Эта функция тоже доступна напрямую
    print(f"Полученные сотрудники (через dirty_main): {employees}")

    print("--- dirty_main.py завершен ---")


# ДОПОЛНИТЕЛЬНОЕ ЗАДАНИИЕ !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
# from application.salary import *
# from application.db.people import *
# from colorama import init, Fore, Style # Импортируем colorama
# import datetime
#
# # Инициализируем colorama
# init()
#
# def display_current_date():
#     """
#     Выводит текущую дату с цветным форматированием.
#     """
#     current_date = datetime.date.today()
#     print(f"{Fore.CYAN}Текущая дата (в dirty_main): {current_date}{Style.RESET_ALL}")
#
# if __name__ == '__main__':
#     print(f"\n{Fore.GREEN}--- Запуск программы 'Бухгалтерия' через dirty_main.py ---{Style.RESET_ALL}")
#
#     # Вызываем функции с выводом даты
#     display_current_date()
#     print(f"{Fore.YELLOW}Вызов calculate_salary (через dirty_main)...{Style.RESET_ALL}")
#     calculate_salary() # Эта функция теперь доступна напрямую
#
#     display_current_date()
#     print(f"{Fore.YELLOW}Вызов get_employees (через dirty_main)...{Style.RESET_ALL}")
#     employees = get_employees() # Эта функция тоже доступна напрямую
#     print(f"{Fore.MAGENTA}Полученные сотрудники (через dirty_main): {employees}{Style.RESET_ALL}")
#
#     print(f"{Fore.GREEN}--- dirty_main.py завершен ---{Style.RESET_ALL}")