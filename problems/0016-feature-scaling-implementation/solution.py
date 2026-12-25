import numpy as np

def feature_scaling(data: np.ndarray) -> (np.ndarray, np.ndarray):
    standardized_data = (data - data.mean(0)) / data.std(0)
    normalized_data = (data - data.min(0)) / (data.max(0) - data.min(0))

    return standardized_data, normalized_data