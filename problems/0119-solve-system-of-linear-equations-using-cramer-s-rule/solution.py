import numpy as  np

# for the determinant

def gaussian_elimination(matrix: list[list[float]]) -> tuple[float, float]:
    
    M = np.array(matrix, dtype=float)
    
    n = len(M)
    sign = 1
    
    for k in range(n):
        p = np.argmax(np.abs(M[k:, k])) + k
        
        # swap rows k and p
        if p != k:
            sign = sign * -1
            
        M[[k, p]] = M[[p, k]]
    
        if M[k, k] == 0:
            return 0.0
            
        for i in range(k + 1, n):
            # factor
            factor = M[i, k] / M[k,k]
            
            # clean row i
            M[i] = M[i] - factor * M[k]
            
        determinant = 1
        
    for i in range(len(M)):
        for j in range(len(M[i])):
            if i == j:
                determinant = determinant * M[i][j]
                
    determinant = determinant * sign 
    
    return determinant 
    
def cramers_rule(A, b):
    # Your code here
    A = np.array(A)
    determinant_A = gaussian_elimination(A)
    
    if determinant_A == 0.0:
        return -1
        
    x = []		
    for i in range(len(A)):
        A_copy = A.copy()
        A_copy[:, i] = b
        
        determinant_A_copy = gaussian_elimination(A_copy)
        
    for i in range(len(A)):
        A_copy = A.copy()
        A_copy[:, i] = b
        
        determinant_A_copy = gaussian_elimination(A_copy)
        ratio = determinant_A_copy / determinant_A
        x.append(ratio)
        
    return x
