import numpy as np
def calculate_eigenvalues(matrix: list[list[float|int]]) -> list[float]:
    matrix_n = np.array(matrix)
    eigenvalues,eiv = np.linalg.eig(matrix_n)
    eigenvalues = np.sort(eigenvalues.real)[::-1]
    # sort(eigenvalues)[::-1]
    return eigenvalues