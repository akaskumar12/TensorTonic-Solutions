import numpy as np

def sigmoid(x: list | float) -> np.ndarray | float:
    arr = np.asarray(x,dtype = "float")

    z = np.exp(-np.abs(arr))

    out = np.where(arr >= 0, 1 / (1 + z), z / (1 + z))

    if arr.ndim == 0:
        return float(out)
    return out