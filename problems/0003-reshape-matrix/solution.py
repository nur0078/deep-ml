import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    #Write your code here and return a python list after reshaping by using numpy's tolist() method
    arr = np.array(a)
    # Reshape is only possible if the total number of elements matches
    if arr.size != new_shape[0] * new_shape[1]:
        return []
    return arr.reshape(new_shape).tolist()