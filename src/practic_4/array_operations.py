import numpy as np


def print_array(arr: np.ndarray):
    print(f"Массив:\n {arr}\nРазмер: {'x'.join(map(str, arr.shape))}")


def sum_rows_and_cols(arr):
    row_sums = np.sum(arr, axis=1)
    col_sums = np.sum(arr, axis=0)
    print(f"Сумма строк: {row_sums}")
    print(f"Сумма столбцов: {col_sums}")


def print_diagonals(arr):
    main_diag = np.diag(arr)
    sec_diag = np.diag(np.fliplr(arr))
    print("Главная диагональ:", main_diag)
    print("Побочная диагональ:", sec_diag)


def count_positives_above_main_diag(arr):
    upper_elements = arr[np.triu_indices_from(arr, k=1)]
    result = np.sum(upper_elements > 0)
    print(
        f"Количество положительных элементов массива, расположенных выше главной диагонали: {result}"
    )


def row_with_max_average(arr):
    row_means = np.mean(arr, axis=1)
    print(
        "Номер строки, в которой среднеарифмитическое значение ее "
        f"элементов имеет максимальное значение: {np.argmax(row_means)}"
    )
