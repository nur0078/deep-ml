import numpy as np

def matrixmul(a, b):
    a, b = np.array(a), np.array(b)
    if a.shape[1] != b.shape[0]:
        return (-1)
    return (a @ b).tolist()