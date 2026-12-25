import numpy as np

def random_split(data: np.ndarray, train_frac: float, validation_frac: float, seed: int = 123) -> list:
    perm = np.random.default_rng(seed).permutation(len(data))
    shuffled = data[perm]
    train_end = int(len(data) * train_frac)
    validation = train_end + int(len(data) * validation_frac)

    return [shuffled[:train_end], shuffled[train_end: validation], shuffled[validation:]]