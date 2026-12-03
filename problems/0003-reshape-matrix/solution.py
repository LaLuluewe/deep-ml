import numpy as np

def reshape_matrix(a: list[list[int | float]], new_shape: tuple[int, int]) -> list[list[int | float]]:
    """
    Write your code here and return a pythin list after
    reshaping by using numpy's tolist() method
    """
    
    list_size = len(a) * len(a[0])
    shape_size = new_shape[0] * new_shape[1]
        
    if list_size != shape_size:
        return []
        
        
    reshaped_a = []
    
    for i in range(len(a)):
        for j in range(len(a[i])):
            reshaped_a.append(a[i][j])
    
    reshaped_matrix = []
    k = 0
    
    for i in range(new_shape[0]):
        elements = []
        for j in range(new_shape[1]):
            elements.append(reshaped_a[k])
            k += 1
            
        reshaped_matrix.append(elements)
        
    return reshaped_matrix
