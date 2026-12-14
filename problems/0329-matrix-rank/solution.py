import numpy as np

def matrix_rank(A: np.ndarray, tol: float = 1e-10) -> int:
    """
    Compute the rank of a matrix.
    
    Args:
        A: Input of shape (m, n)
        tol: Tolerance for considering values as zero
        
    Returns:
        The rank of the matrix(integer)
    """
    
    # Your code here
    
    M = A.astype(float)
    rows, cols = M.shape
    row = 0
    
    for col in range(cols):
        
        if row == rows:
            break 
        
        p = np.argmax(np.abs(M[row, col])) + row 
        
        if abs(M[p, col]) <= tol:
            continue 
            
        for i in range(row + 1, rows):
            factor = M[i, col] / M[row, col]
            M[i] = M[i] - factor * M[row]
            
        row += 1
        
    return row 
    