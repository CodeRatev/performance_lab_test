import sys
from decimal import Decimal

def read_ellipse_file(path_to_file):
    try:
        with open(path_to_file) as file:
            lines_in_file = file.readlines()
            if len(lines_in_file) != 2:
                raise ValueError("Файл с координатами центра и радиуса эллипса должен содержать ровно 2 строки")
            x_center_coordinate, y_center_coordinate = map(Decimal, lines_in_file[0].split())
            x_radius, y_radius = map(Decimal, lines_in_file[1].split())
            for value in [x_center_coordinate, y_center_coordinate, x_radius, y_radius]:
                if not (-10**38 <= value <= 10**38):
                    raise ValueError("Значения должны находиться в диапазоне от -10**38 до 10**38")
            if x_radius <= 0 or y_radius <= 0:
                raise ValueError("Радиусы не могут быть отрицательными")
            return x_center_coordinate, y_center_coordinate, x_radius, y_radius
    except Exception as e:
        print(f"Возникла ошибка при чтении файла с координатами и радиусом эллипса: {e}")
           
def read_points_file(path_to_file):
    try:
        with open(path_to_file) as file:
            points = [tuple(map(Decimal, one_line.split())) for one_line in file.readlines()]
        if not (1 <= len(points) <= 100):
            raise ValueError("Допустимое количество заданных точек в файле - от 1 до 100")
        for x_coordinate, y_coordinate in points:
            if not (-10**38 <= x_coordinate <= 10**38 and -10**38 <= y_coordinate <= 10**38):
                raise ValueError("Значения координат точек должны находиться в диапазоне от -10**38 до 10**38")
        return points
    except Exception as e:
        print(f"Возникла ошибка при чтении файла с координатами точек: {e}")

def main():
    arguments = sys.argv
    if len(arguments) != 3:
        print(f"Вы ввели {len(arguments)} аргументов. Необходимо ввести ровно 3 агрумента. Команда должна выглядеть следующим образом: python task2.py circle.txt")
        return
    
    ellipse_coordinates = arguments[1]
    points_coordinates = arguments[2]
    
    x_center_coordinate, y_center_coordinate, x_radius, y_radius = read_ellipse_file(ellipse_coordinates)
    points = read_points_file(points_coordinates)

    for x_coordinate, y_coordinate in points:
        value = ((x_coordinate - x_center_coordinate) ** 2) / (x_radius ** 2) + ((y_coordinate - y_center_coordinate) ** 2) / (y_radius ** 2)

        if value == 1:
            print(0)
        elif value < 1:
            print(1)
        else:
            print(2)

if __name__ == "__main__":
    main()

            