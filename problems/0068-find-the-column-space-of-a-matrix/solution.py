import numpy as np

def rref(matrix):
    M = np.array(matrix, dtype=float)
    
    rows, cols = M.shape 
    
    row = 0
    
    for col in range(cols):
        if row == rows:
            break 
            
        p = np.argmax(np.abs(M[row:, col])) + row
        
        if np.isclose(M[p, col], 0):
            continue 
            
            
        M[[row, p]] = M[[p, row]]
        M[row] = M[row] / M[row, col]
        
        for i in range(rows):
            if i == row:
                continue 
                
            M[i] = M[i] - M[i, col] * M[row]
            
        row += 1
        
    return np.round(M, 8)

def matrix_image(A):
    
    A_new = rref(A)
    
    rows, cols = A_new.shape
    
    col_nums = []
    
    for row in A_new:
        for i in range(len((row))):
            if not np.isclose(row[i], 0):
                col_nums.append(i)
                break 
    
    new_col_maybe = A[:, col_nums]
    
    return new_col_maybe