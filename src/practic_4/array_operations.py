import numpy as np


def print_array(arr: np.ndarray):
    print(f"Массив:\n {arr}\nРазмер: {'x'.join(map(str, arr.shape))}")


def sum_rows_and_cols(arr):
    row_sums = np.sum(arr, axis=1)
    col_sums = np.sum(arr, axis=0)
    print(f"Сумма строк: {row_sums}")
    print(f"Сумма столбцов: {col_sums}")
