import numpy as np
def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.
    sc = []

    a = np.array(a)
    b = np.array(b)
    if len(a) != len(b):
        return -1
    else:
        ans = 0
        for i in range(len(a)):

            ans = a[i] @ b
            sc.append(ans)
        return sc
