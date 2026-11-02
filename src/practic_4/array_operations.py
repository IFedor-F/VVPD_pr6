import numpy as np


def print_array(arr: np.ndarray):
    print(f"Массив:\n {arr}\nРазмер: {'x'.join(map(str, arr.shape))}")


def count_positives_above_main_diag(arr):
    upper_elements = arr[np.triu_indices_from(arr, k=1)]
    result = np.sum(upper_elements > 0)
    print(
        f"Количество положительных элементов массива, расположенных выше главной диагонали: {result}"
    )
