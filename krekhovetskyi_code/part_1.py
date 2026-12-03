"""
Part 1: парсер CNF-файлів у форматі DIMACS.
"""

def read_cnf(pathname:str):
    """
    reads a cnf file and returns amount of variables(x1, x2, ...) and clauses
    """
    var_num = None
    clauses = []
    with open(pathname, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                if line.startswith("c"):
                    continue
                if line.startswith("p"):
                    if var_num is not None:
                        print("Повторний заголовок:", line)
                        return None
                    header = line.split()
                    if len(header) != 4 or header[0] != "p" or header[1] != "cnf":
                        print("Некоректний заголовок:", line)
                        return None
                    if not header[2].isdigit() or not header[3].isdigit():
                        print("N та M мають бути невід'ємними числами:", line)
                        return None

                    var_num = int(line.split()[2])
                    clause_num = int(header[3])

                else:
                    if var_num is None:
                        print("Немає заголовка перед диз'юнкцією:", line)
                        return None
                    parts = line.split()

                    for el in parts:
                        if "-" in el:
                            el = el.removeprefix("-")
                        if not el.isdigit():
                            print("Очікується ціле число:", line)
                            return None


                    if parts[-1] != "0":
                        print("Рядок має закінчуватися нулем:", line)
                        return None
                    for el in parts[:-1]:
                        number = int(el)
                        if number == 0 or abs(number) > var_num:
                            print("Некоректний номер змінної:", line)
                            return None
                    if "0" in parts[:-1]:
                        print("0 не може бути змінною:", line)
                        return None

                    if len(parts) == 3:
                        clauses.append((int(parts[0]), int(parts[1])))
                    elif len(parts) == 2:
                        clauses.append((int(parts[0]), int(parts[0])))

                    else:
                        print("Некоректний рядок:", line.strip())
                        return None
    if var_num is None:
        print("У файлі немає заголовка")
        return None
    if len(clauses) != clause_num:
        print("Очікувалось диз'юнкцій:", clause_num, "знайдено:", len(clauses))
        return None
    return var_num, clauses

if __name__ == "__main__":
    print(read_cnf("examples/example1.cnf"))