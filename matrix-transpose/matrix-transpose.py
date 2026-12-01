import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    rows = len(A)
    col = len(A[0])

    res = np.zeros((col, rows))

    for i in range(rows):
        for j in range(col):
            res[j][i] = A[i][j]
    return res