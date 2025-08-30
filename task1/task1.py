import sys

def path(n, m):
    cycle_array = [item for item in range (1, n + 1)]
    visited_positions = set()
    current_index = 0
    path = []
    while (current_index) not in visited_positions:
        path.append(cycle_array[current_index])
        visited_positions.add(current_index)
        current_index = (current_index + m - 1) % n
    return path

def main():
    arguments = sys.argv
    if len(arguments) != 5:
        print(f"Вы ввели {len(arguments)} аргументов. Необходимо ввести ровно 5 аргументов. Команда должна выглядеть следующим образом: python task1.py n1 m1 n2 m2")
        return
    
    n1, m1, n2, m2 = map(int, arguments[1:5])

    result_path1 = path(n1, m1)
    result_path2 = path(n2, m2)

    result_path = ''.join(map(str, result_path1 + result_path2))
    print(result_path)

if __name__ == "__main__":
    main()