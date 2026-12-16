import numpy as np

def transform_basis(B: list[list[int]], C:list[list[int]]) -> list[list[float]]:
    
    C_inverse = np.linalg.inv(C)
    
    P = C_inverse @ B
    
    P = np.round(P, 4)
    
    return P
    