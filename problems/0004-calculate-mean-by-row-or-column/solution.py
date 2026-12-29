import numpy as np
def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    matrix_n = np.array(matrix)
    if mode == 'column':
        return np.mean(matrix_n, axis = 0)
    else:
        return np.mean(matrix_n, axis = 1)
    return means