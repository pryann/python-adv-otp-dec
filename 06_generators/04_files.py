import csv
from os import path


def read_whole_file(full_path):
    with open(full_path, "r") as f:
        reader = csv.reader(f, delimiter=",")
        return [row for row in reader]


def read_file_gen(full_path):
    with open(full_path, "r") as f:
        reader = csv.reader(f, delimiter=",")
        yield from reader


if __name__ == "__main__":
    file_path = path.join("06_generators", "survey_results_public.csv")
    result = read_whole_file(file_path)

    result_gen = read_file_gen(file_path)
    print(next(result_gen))
    # for row in result_gen:
    #     print(row)
