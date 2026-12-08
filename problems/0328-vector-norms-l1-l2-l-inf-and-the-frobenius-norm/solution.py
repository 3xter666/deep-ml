import numpy as np

def compute_norm(arr: np.ndarray, norm_type: str) -> float:
    arr = np.asarray(arr)

    if norm_type == 'frobenius':
        if arr.ndim != 2:
            raise ValueError("Frobenius norm requires a 2D array")
        total = 0.0
        for row in arr:
            for val in row:
                total += float(val) * float(val)
        return float(total ** 0.5)

    flat = arr.ravel()

    if norm_type == 'l1':
        total = 0.0
        for val in flat:
            total += abs(float(val))
        return float(total)

    elif norm_type == 'l2':
        total = 0.0
        for val in flat:
            total += float(val) * float(val)
        return float(total ** 0.5)

    elif norm_type == 'linf':
        if flat.size == 0:
            return 0.0
        max_val = 0.0
        for val in flat:
            max_val = max(max_val, abs(float(val)))
        return float(max_val)

    raise ValueError("Invalid")