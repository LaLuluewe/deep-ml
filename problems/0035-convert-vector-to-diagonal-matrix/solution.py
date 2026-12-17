import numpy as np

def make_diagonal(x):

    matrix = []

    for i in range(len(x)):
        new_vector = []
        for j in range(len(x)):
            if j == i:
                new_vector.append(x[i])
            else:
                new_vector.append(0)
        
        matrix.append(new_vector)

    return np.array(matrix, dtype=float)
