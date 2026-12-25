import numpy as np

def welford_stats(data, ddof=1):
    # data: iterable of numbers
    # return (count, mean, variance)
    
    if len(data) == 0:
        return (0, 0.0, 0.0)
        
    count = 0
    mean = 0
    variance = 0

    mean = np.mean(data)
    count = len(data)
    variance = np.var(data, ddof=ddof)
    
    if count - ddof <= 0:
        variance = 0.0
        
    return (count, mean, variance)