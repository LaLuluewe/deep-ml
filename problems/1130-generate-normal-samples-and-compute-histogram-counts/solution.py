import numpy as np

def fn(seed, mean, std, n, bins):
    np.random.seed(seed)
    
    
    generating_numbers = np.random.normal(mean, std, n)
    counts, edges  = np.histogram(generating_numbers, bins=bins)
    counts = counts.tolist()
    edges = edges.tolist()
    
    return (counts, edges)