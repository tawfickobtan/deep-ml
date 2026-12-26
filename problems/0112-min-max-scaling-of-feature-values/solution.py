import numpy as np
def min_max(x: list[float]) -> list[float]:
    x = np.array(x)
    return (x - x.min()) / (x.max() - x.min())