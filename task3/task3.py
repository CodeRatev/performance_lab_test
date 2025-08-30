import json
import sys

def read_json_file(path):
    with open(path, 'r') as file:
        return json.load(file)
    
def write_to_json_file(data, path):
    with open(path, 'w') as file:
        json.dump(data, file, indent = 4)

def write_values(tests, values_array):
    for test in tests:
        test_id = test.get("id")
        if test_id in values_array:
            test["value"] = values_array[test_id]
        if "values" in test:
            write_values(test["values"], values_array)

def main():
    arguments = sys.argv
    if len(arguments) != 4:
        print(f"Вы ввели {len(arguments)} аргументов. Необходимо ввести ровно 4 аргумента. Команда должна выглядеть следующим образом: python task3.py values.json tests.json report.json")
        return
    
    values_file_path, tests_file_path, report_file_path = arguments[1:]

    values_data = read_json_file(values_file_path)
    values_array = {item["id"]: item["value"] for item in values_data["values"]}

    tests_data = read_json_file(tests_file_path)
    write_values(tests_data["tests"], values_array)
    write_to_json_file(tests_data, report_file_path)
    
if __name__ == "__main__":
    main()