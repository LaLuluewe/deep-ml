import numpy as np

def rref(matrix):
    # Your code here
    M = np.array(matrix, dtype=float)
    
    rows, cols = M.shape
    
    row = 0
    
    #print(rows, cols)
    
    for col in range(cols):
        if row == rows:
            break
        
        p  = np.argmax(np.abs(M[row:, col])) + row
        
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
    