import numpy as np


def print_array(arr: np.ndarray):
    print(f"Массив:\n {arr}\nРазмер: {'x'.join(map(str, arr.shape))}")


def sum_positives_in_nonzero_rows(arr):
    no_zeros_mask = np.all(arr != 0, axis=1)
    valid_rows = arr[no_zeros_mask]
    result = np.sum(valid_rows[valid_rows > 0])
    print(
        f"Сумма положительных элементов двумерного массива, которые стоят в строках,"
        f"не содержащих нулевых элементов: {result}"
    )
