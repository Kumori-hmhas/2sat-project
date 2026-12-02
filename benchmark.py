"""Compare the performance of 2-SAT solving algorithms."""
import time
import random
import matplotlib.pyplot as plt

def measure_time(algorithm, n, clauses):
    """Measure the execution time of the given algorithm."""
    start = time.perf_counter()
    algorithm(n, clauses)
    end = time.perf_counter()
    result = end - start
    return result


def generate_formula(n, m):
    """Generate a random 2-SAT formula."""
    clauses = []
    for _ in range(m):
        a = random.randint(1, n) * random.choice([-1,1])   #обираємо значення і його знак
        b = random.randint(1, n) * random.choice([-1,1])
        clause = (a,b)
        clauses.append(clause)
    return clauses


def compare_algorithms(warshall, scc):
    """Compare the execution times of two algorithms."""
    sizes = [10, 20, 50, 100]   #кількість змінних
    warshall_sizes = []
    scc_sizes = []
    for n in sizes:
        m = 2 * n # кількість умов
        clauses = generate_formula(n, m)
        warshall_time = measure_time(warshall, n, clauses)# замінити на потрібну назву функції
        scc_time = measure_time(scc, n, clauses)# замінити на потрібну назву функції
        warshall_sizes.append(warshall_time)
        scc_sizes.append(scc_time)
    return sizes, warshall_sizes, scc_sizes


def plot_results(sizes, warshall_times, scc_times):
    """Plot the execution times of both algorithms."""
    plt.figure() #порожнє поле
    plt.plot(sizes, warshall_times, label="Воршалл")
    plt.plot(sizes, scc_times, label="SCC")
    plt.grid(True) #сітку додаєм
    plt.xlabel("Кількість змінних")
    plt.ylabel("Час виконання (с)")
    plt.title("Порівняння швидкості алгоритмів")
    plt.legend()
    plt.show()

# plot_results(
#     [10, 20, 50, 100],
#     [0.1, 0.3, 0.8, 2.5],
#     [0.01, 0.05, 0.1, 0.2]
# )
