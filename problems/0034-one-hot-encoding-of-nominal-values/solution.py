import numpy as np

def to_categorical(x, n_col=None):
    res = np.zeros((len(x), n_col or (max(x) + 1)))

    for i in range(len(x)):
        res[i][x[i]] = 1
    
    return res