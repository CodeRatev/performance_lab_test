import sys

def read_file(path_to_file):
    with open(path_to_file) as file:
        nums = [int(line.strip()) for line in file]
    return nums

def calculation(nums):
    sorted_array = sorted(nums)
    array_length = len(sorted_array)
    odd_sum, even_sum_1, even_sum_2 = 0, 0, 0

    if array_length == 0:
        print("Минимальное количество ходов: 0")
    
    if array_length % 2 == 1:
        median_value = sorted_array[array_length // 2]
        for item in sorted_array:
            odd_sum += abs(item - median_value)
        return odd_sum
    
    else:
        even_median_value_1 = sorted_array[array_length // 2 - 1]
        even_median_value_2 = sorted_array[array_length // 2]
        for item in sorted_array:
            even_sum_1 += abs(item - even_median_value_1)
            even_sum_2 += abs(item - even_median_value_2)
        return min(even_sum_1, even_sum_2)
    
def main():
    arguments = sys.argv
    if len(arguments) != 2:
        print(f"Вы ввели {len(arguments)} аргументов. Необходимо ввести ровно 2 аргумента. Команда должна выглядеть следующим образом: python task4.py numbers.txt")
        return
    
    path_to_file = arguments[1]
    nums = read_file(path_to_file)
    number_of_moves = calculation(nums)

    if number_of_moves <= 20:
        print(number_of_moves)
    
    else:
        print("20 ходов недостаточно для приведения всех элементов массива к одному числу")

if __name__ == "__main__":
    main()