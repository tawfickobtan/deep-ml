import numpy as np

def standard_scaler(X_train: np.ndarray, X_test: np.ndarray) -> np.ndarray:
    std = X_train.std(0)
    for i in range(len(std)):
        if std[i] == 0: std[i] = 1
    return(X_test - X_train.mean(0)) / std

