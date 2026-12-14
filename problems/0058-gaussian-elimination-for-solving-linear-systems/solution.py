import numpy as np

def gaussian_elimination(A, b):
    """
    Solves the system Ax = b using
    Gaussian Elimination with partial pivoting.
    
    :param A: Coefficient matrix
    :param B: Right-hand side vector
    :return: Solution vector x
    """
    M = np.column_stack((A, b))
    #print(M)
    n = len(b)
    
    for k in range(n):
        # find p
        p = np.argmax(np.abs(M[k:, k])) + k
        # swap rows k and p
        M[[k, p]] = M[[p, k]]
        
        for i in range(k + 1, n):
            # factor
            factor = M[i, k] / M[k, k]
            # clean row i
            M[i] = M[i] - factor * M[k]
    
    
    x = np.zeros(n)
    
    for i in range(n - 1, -1, -1): # bottom row first
        total = M[i, n]
        
        for j in range(i + 1, n): # unknowns already solved
            total = total - M[i, j] * x[j]
            
        x[i] = total / M[i, i]
        
    result = np.round(x, 8).tolist()
    
    return result