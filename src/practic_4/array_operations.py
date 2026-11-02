import numpy as np


def print_array(arr: np.ndarray):
    print(f"Массив:\n {arr}\nРазмер: {'x'.join(map(str, arr.shape))}")


def row_with_max_average(arr):
    row_means = np.mean(arr, axis=1)
    print(
        f"Номер строки, в которой среднеарифмитическое значение ее элементов имеет максимальное значение: {np.argmax(row_means)}"
    )
