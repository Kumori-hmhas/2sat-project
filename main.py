"""Command-line interface for the 2-SAT solver."""
import os
def show_menu():
    """Display the main menu."""
    print("""
    Вітаємо у програмі для розв'язання задачі 2-SAT!

    1. Розв'язати задачу алгоритмом Воршалла
    2. Розв'язати задачу через компоненти сильної зв'язності
    3. Порівняти швидкість алгоритмів
    4. Розв'язати задачу з вечіркою
    5. Вийти з програми""")

def get_choice():
    """Get and validate the user's choice."""
    while True:
        choice = input("Введіть число від 1 до 5: " )
        choice = choice.strip()
        if choice in ['1', '2', '3', '4', '5']:
            print(f"Ви обрали {choice} пункт. ")
            return choice
        else:
            print("Некоректний вибір. Спробуйте ще раз.")

def get_filename():
    """Get and validate the input file path."""
    while True:
        filename = input("Введіть шлях до файлу: ")
        filename = filename.strip()
        if os.path.isfile(filename):
            return filename
        else:
            print("Файл не знайдено. Спробуйте ще раз.")

def print_result(result):
    """Display the result of the 2-SAT solver."""
    if result is None:
        print("Розв'язку не існує")
    else:
        print("Розв'язок існує")
        for variable, value in result.items():
            print(f"x{variable} = {value}")

def main():
    """Run the main menu and handle the user's choice."""
    while True:
        show_menu()
        choice = get_choice()
        if choice == "5":
            break
        filename = get_filename()
        #запуск функцій які виконують основну роботу
        print(print_result(result))

if __name__ == "__main__":
    main()