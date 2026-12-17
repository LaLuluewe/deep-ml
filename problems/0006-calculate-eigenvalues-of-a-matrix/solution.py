import math 

def calculate_eigenvalues(matrix: list[list[float|int]]) -> list[float]:
    
    tr_A = matrix[0][0] + matrix[1][1]
    det_A =(matrix[0][0] * matrix[1][1]) - (matrix[0][1] * matrix[1][0])
    a = 1
    
    eigen1 = (tr_A + math.sqrt((tr_A ** 2) - 4.0 * det_A)) / (2 * a)
    eigen2 = (tr_A - math.sqrt((tr_A ** 2) - 4.0 * det_A)) / (2 * a)

    eigenvalues = []
    
    eigenvalues.append(eigen1)
    eigenvalues.append(eigen2)
    
    eigenvalues.sort(reverse=True)

    return eigenvalues