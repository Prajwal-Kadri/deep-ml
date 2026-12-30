import numpy as np

def transform_matrix(A: list[list[int|float]], T: list[list[int|float]], S: list[list[int|float]]) -> list[list[int|float]]:
    a = np.array(A)
    t = np.array(T)
    s = np.array(S)
    first = a@s
    if (np.linalg.matrix_rank(s) != s.shape[0]) or (np.linalg.matrix_rank(t) != t.shape[0]):
        return -1
    try:
        t_inv = np.linalg.inv(t)
    except ValueError as e:
        return -1
    transformed_matrix = t_inv@first
    return transformed_matrix