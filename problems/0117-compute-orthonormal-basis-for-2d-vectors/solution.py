import numpy as np
import math

def orthonormal_basis(vectors: list[list[float]], tol: float = 1e-10) -> list[np.ndarray]:
    
    # Your code here
    
    # step 1, first basis vector
        
    #magnitude = math.sqrt((vectors[0][0] ** 2) + (vectors[0][1] ** 2))

    #e1 = vectors[0][0] / magnitude
    #e2 = vectors[0][1] / magnitude

    new_list = []
    
    for i in range(len(vectors)):		
        v = vectors[i]
        for j in range(len(new_list)):
            projection = np.dot(v, new_list[j]) * new_list[j]
            
            v = v - projection 
        
        if np.linalg.norm(v) > tol:
            # normalize 
            magnitude = math.sqrt((v[0] ** 2) + (v[1] ** 2))
            
            e1 = v[0] / magnitude
            e2 = v[1] / magnitude 
            
            new_list.append(np.array([e1, e2]))
    
    return new_list