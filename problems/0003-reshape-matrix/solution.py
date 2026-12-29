import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    #Write your code here and return a python list after reshaping by using numpy's tolist() method
    a_n = np.array(a)
    try:
        return a_n.reshape(new_shape)
    except ValueError as e:
        return []
    return reshaped_matrix