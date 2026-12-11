import numpy as np

def rank_of(vectors):
    """
    Count the pivots (stair steps) after
    tidying the table.
    """
    
    # make a float copy, so the original is never changed
    
    table = []
    
    for vector in vectors:
        row = []
        
        for number in vector:
            row.append(float(number))
            
        table.append(row)
        
    # nothing to tidy
    if len(table) == 0:
        return 0
        
    n_rows = len(table)
    n_cols = len(table[0])
    
    pivots = 0 # how many stair steps we have found so far
    row = 0 # the row where the next step should go
    
    # go through the columns, left to right
    for col in range(n_cols):
        
        # no rows left to put a step in
        if row == n_rows:
            break
            
        # look down this column (from row 'row' downward)
        # for a number that is not zero
        found = -1
        
        for r in range(row, n_rows):
            if abs(table[r][col]) > 1e-10:
                found = r
                break
                
        # all zeros -> tgis column has no step, skip it
        # ('row' stays where it is)
        if found == -1:
            continue
            
        # swap the row we found up into position 'row'
        temp = table[row]
        table[row] = table[found]
        table[found] = temp
        
        # make zeros below the pivot
        pivot = table[row][col]
        
        for r in range(row + 1, n_rows):
            multiple = table[r][col] / pivot
            
            for c in range(col, n_cols):
                table[r][c] = table[r][c] - multiple * table[row][c]
                
        # count the step, and move down one row
        pivots += 1
        row += 1
        
    return pivots
    
def is_linearly_independent(vectors: list[list[float]]) -> bool:
    
    if len(vectors) == 0:
        return True
    """
    Check if a set of vectors is linearly independent.
    
    Args:
        vectors: List of vectors, where each vector
        is a list of floats.
                All vectors must have the same dimension.
    
    Returns:
        True if vectors are linearly independent,
        False otherwise.
    """
    
    rows = len(vectors)
    cols = len(vectors[0])
    
    transposed = []
    
    for c in range(cols):
        new_row = []
        
        for r in range(rows):
            new_row.append(vectors[r][c])
            
        transposed.append(new_row)
        
    rank = rank_of(transposed)
    number_of_vectors = len(vectors)
    
    return rank == number_of_vectors