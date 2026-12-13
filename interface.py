import tkinter as tk
from tkinter import filedialog
from main import read_cnf, warshall
from tkinter import messagebox
from main import compare_algorithms, scc_benchmark, plot_results

def choose_file():
    """Відкриває вікно для вибору CNF-файла."""
    filename = filedialog.askopenfilename()
    if filename:
        file_path.set(filename)
def solve():
    """Розв'язує формулу обраним алгоритмом та виводить результат."""
    filename = file_path.get()
    selected_algorithm = algorithm.get()
    if not filename:
        messagebox.showerror("Помилка", "Оберіть файл")
        return
    parsed = read_cnf(filename)
    if parsed is None:
        messagebox.showerror("Помилка", "Некоректний файл")
        return
    n, clauses = parsed
    if selected_algorithm == "scc":
        result = scc_benchmark(n, clauses)
    elif selected_algorithm == "warshall":
        result = warshall(n, clauses)
    elif selected_algorithm == "both":
        result = scc_benchmark(n, clauses), warshall(n, clauses)
    else:
        messagebox.showerror("Помилка", "Невідомий алгоритм")
        return
    result_box.delete("1.0", tk.END)
    result_box.insert(tk.END, str(result))

def benchmark():
    try:
        sizes = [int(number) for number in sizes_entry.get().split()]
        if not sizes or any(number <= 0 for number in sizes):
            raise ValueError
    except ValueError:
        messagebox.showerror("Помилка", "Введіть додатні цілі числа")
        return
    sizes, warshall_times, scc_times = compare_algorithms(warshall, scc_benchmark, sizes)
    plot_results(sizes, warshall_times, scc_times)

def save_result():
    result = result_box.get("1.0", tk.END).strip()
    if not result:
        messagebox.showerror("Помилка", "Немає результату")
        return
    filename = filedialog.asksaveasfilename(defaultextension=".txt")
    if filename:
        try:
            with open(filename, "w", encoding="utf-8") as file:
                file.write(result)
        except OSError:
            messagebox.showerror("Помилка", "Не вдалося зберегти файл")

window = tk.Tk()
window.title("2-SAT Solver")
window.geometry("600x700")
window.configure(bg="#f0f4f8")
window.option_add("*Font", "Segoe 11")
window.option_add("*Label.Background", "#f0f4f8")
window.option_add("*Radiobutton.Background", "#f0f4f8")
window.option_add("*Button.Background", "#2563eb")
window.option_add("*Button.Foreground", "white")
window.option_add("*Button.Relief", "flat")
window.option_add("*Button.Cursor", "hand2")
tk.Label(window, text="2-SAT SOLVER",font=("Segoe UI", 24, "bold"),fg="#1e293b").pack(pady=15)

file_path = tk.StringVar()
tk.Label(window, text="Оберіть CNF-файл").pack(anchor="w", padx=60) #вирівнює по лівому краю по 60 пікселів
tk.Entry(window, textvariable=file_path, width=60).pack(anchor="w", padx=60)
tk.Button(window, text="Обрати файл", command=choose_file).pack(anchor="w", padx=60)

algorithm = tk.StringVar(value="warshall")
tk.Label(window, text="Оберіть алгоритм").pack()
tk.Radiobutton(window, text="Warshall",variable=algorithm, value="warshall").pack(anchor="w", padx=60)
tk.Radiobutton(window, text="SCC",variable=algorithm, value="scc").pack(anchor="w", padx=60)
tk.Radiobutton(window, text="Both", variable=algorithm, value="both").pack(anchor="w", padx=60)

tk.Button(window, text="Розв'язати формулу",command=solve).pack(pady=10)
tk.Label(window, text="Результат").pack(pady=5)
result_box = tk.Text(window, height=6, width=60)
result_box.pack()

tk.Label(window, text="Розміри для бенчмарку").pack(pady=5)
sizes_entry = tk.Entry(window, width=40)
sizes_entry.insert(0, "50 100 200 400")
sizes_entry.pack()
tk.Button(window, text="Порівняти алгоритми",command=benchmark).pack(pady=10)
tk.Button(window, text="Зберегти результат",command=save_result).pack(pady=5)
tk.Button(window, text="Вийти",command=window.destroy).pack(pady=5)
window.mainloop()