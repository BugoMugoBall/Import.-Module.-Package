try:
    from application.salary import calculate_salary
    from application.db.people import get_employees
except ImportError as e:
    print(f"Ошибка импорта: {e}. Убедитесь, что структура проекта верна.")
    exit(1) # Выход, если импорт не удался

import datetime

def display_current_date():
    """
    Выводит текущую дату.
    """
    current_date = datetime.date.today()
    print(f"Текущая дата: {current_date}")

# Основная точка входа в программу
if __name__ == '__main__':
    print("--- Запуск основной программы 'Бухгалтерия' ---")

    # Вызываем функции с выводом даты
    display_current_date()
    calculate_salary()

    display_current_date()
    employees = get_employees()
    print(f"Полученные сотрудники: {employees}")

    print("--- Программа завершена ---")


# ДОПОЛНИТЕЛЬНОЕ ЗАДАНИИЕ !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
# import datetime
# from application.salary import calculate_salary
# from application.db.people import get_employees
# from colorama import init, Fore, Style # Импортируем colorama
#
# # Инициализируем colorama для работы в Windows
# init()
#
# def display_current_date():
#     """
#     Выводит текущую дату с цветным форматированием.
#     """
#     current_date = datetime.date.today()
#     print(f"{Fore.CYAN}Текущая дата: {current_date}{Style.RESET_ALL}")
#
# if __name__ == '__main__':
#     print(f"{Fore.GREEN}--- Запуск основной программы 'Бухгалтерия' ---{Style.RESET_ALL}")
#
#     # Вызываем функции с выводом даты
#     display_current_date()
#     print(f"{Fore.YELLOW}Вызов calculate_salary...{Style.RESET_ALL}")
#     calculate_salary()
#
#     display_current_date()
#     print(f"{Fore.YELLOW}Вызов get_employees...{Style.RESET_ALL}")
#     employees = get_employees()
#     print(f"{Fore.MAGENTA}Полученные сотрудники: {employees}{Style.RESET_ALL}")
#
#     print(f"{Fore.GREEN}--- Программа завершена ---{Style.RESET_ALL}")