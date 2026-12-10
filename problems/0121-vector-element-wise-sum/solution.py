def vector_sum(a: list[int|float], b: list[int|float]) -> list[int|float]:
    """
    Return the element-wise sum of vectors
    'a' and 'b'.
    
    If vectors have differewnt lengths, return -1
    """
    
    if len(a) != len(b):
        return -1
        
    new_vector = []
    
    for i in range(len(a)):
        sum_of_single_element = a[i] + b[i]
        
        new_vector.append(sum_of_single_element)


    return new_vector