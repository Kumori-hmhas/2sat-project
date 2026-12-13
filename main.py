"""Command-line interface for the 2-SAT solver."""
import os
import sys
import argparse
import subprocess
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))
from benchmark import compare_algorithms, plot_results
from parser import read_cnf
from warshall import find_assignment as warshall
from solver_scc import find_assignment as scc_assignment

def show_menu():
    """Display the main menu."""
    print("""
1. Розв'язати задачу алгоритмом Воршалла
2. Розв'язати задачу через компоненти сильної зв'язності
3. Порівняти швидкість алгоритмів
4. Відкрити графічний інтерфейс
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
        for variable, value in sorted(result.items()):
            print(f"x{variable} = {value}")

def scc_benchmark(n, clauses):
    return scc_assignment(n, clauses)

def get_sizes():
    while True:
        answer = input(
        """
Введіть розміри через пробіл
(Enter — стандартні 50, 100, 200, 400):
"""
    ).strip()
        if answer == '':
            return [50, 100, 200, 400]
        try:
            sizes = []
            answer = answer.split()
            for number in answer:
                number = int(number)
                if number <= 0:
                    raise ValueError
                sizes.append(number)
            return sorted(sizes)
        except ValueError:
            print("Неправильний ввід")
            continue

def parse_arguments():
    parser = argparse.ArgumentParser()
    parser.add_argument("filename", nargs="?")
    parser.add_argument("--algorithm", choices=["warshall", "scc", "both"], default="warshall", help="Оберіть алгоритм розв'язання формули")
    parser.add_argument("--benchmark", action="store_true")
    parser.add_argument("--sizes", nargs="+", type=int, default=[50, 100, 200, 400])
    parser.add_argument("--output", type=str, default=None)
    args = parser.parse_args()
    for number in args.sizes:
        if number <= 0:
            parser.error("Sizes must be positive integers")
    if args.benchmark is True and args.filename is not None:
        parser.error("Оберіть одну функцію")
    if args.benchmark is True and args.output is not None:
        parser.error("Збереження результатів бенчмарку у файл не підтримується")
    return args
def main():
    """Run the main menu and handle the user's choice."""
    if len(sys.argv) == 1:
        print("Вітаємо у програмі для розв'язання задачі 2-SAT!")
        while True:
            show_menu()
            choice = get_choice()
            if choice == '1' or choice == '2':
                filename = get_filename()
                parsed = read_cnf(filename)
                if  parsed is None:
                    print('Некоректний ввід')
                    continue
                n, clauses = parsed
                if choice == '1':
                    result = warshall(n, clauses)
                    print_result(result)
                elif choice == '2':
                    result = scc_benchmark(n, clauses)
                    print_result(result)
            elif choice == '3':
                sizes = get_sizes()
                print("Виконується порівняння алгоритмів. Зачекайте...")
                sizes, warshall_times, scc_times = compare_algorithms(warshall, scc_benchmark, sizes)
                print("Зараз відкриється графік. Закрийте його, щоб продовжити роботу.")
                plot_results(sizes, warshall_times, scc_times)
                continue
            elif choice == '4':
                path = os.path.join(os.path.dirname(__file__), "interface.py")
                subprocess.run([sys.executable, path])
            elif choice == "5":
                break
            answer = input("Бажаєте продовжити роботу? (y/n): ").strip().lower()
            while answer not in ['y', 'n']:
                answer = input("Бажаєте продовжити роботу? (y/n): ").strip().lower()
            if answer == 'n':
                break
    else:
        args = parse_arguments()
        if args.benchmark:
            sizes = args.sizes
            print("Виконується порівняння алгоритмів. Зачекайте...")
            sizes, warshall_times, scc_times = compare_algorithms(warshall, scc_benchmark, sizes)
            print("Зараз відкриється графік. Закрийте його, щоб продовжити роботу.")
            plot_results(sizes, warshall_times, scc_times)

        elif args.filename is not None:
            if not os.path.isfile(args.filename):
                print("Файл не знайдено:", args.filename)
                return
            parsed = read_cnf(args.filename)
            if parsed is None:
                return
            n, clauses = parsed
            if args.algorithm == "scc":
                result = scc_benchmark(n, clauses)
                print_result(result)
            elif args.algorithm == "warshall":
                result = warshall(n, clauses)
                print_result(result)
            elif args.algorithm == "both":
                result = scc_benchmark(n, clauses), warshall(n, clauses)
                print("SCC:")
                print_result(result[0])
                print("Warshall:")
                print_result(result[1])
            if args.output is not None:
                try:
                    with open(args.output, 'w', encoding = 'utf-8')as file:
                       file.write(str(result))
                except OSError:
                    print("Не вдалося записати результат")
        else:
            print("Зазначте шлях до файлу")





if __name__ == "__main__":
    main()