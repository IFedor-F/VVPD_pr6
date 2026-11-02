import numpy as np


def print_array(arr: np.ndarray):
    print(f"Массив:\n {arr}\nРазмер: {'x'.join(map(str, arr.shape))}")


def print_diagonals(arr):
    main_diag = np.diag(arr)
    sec_diag = np.diag(np.fliplr(arr))
    print("Главная диагональ:", main_diag)
    print("Побочная диагональ:", sec_diag)
