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


def sum_positives_in_nonzero_rows(arr):
    no_zeros_mask = np.all(arr != 0, axis=1)
    valid_rows = arr[no_zeros_mask]
    result = np.sum(valid_rows[valid_rows > 0])
    print(
        "Сумма положительных элементов двумерного массива, которые стоят в строках,"
        f"не содержащих нулевых элементов: {result}"
    )
