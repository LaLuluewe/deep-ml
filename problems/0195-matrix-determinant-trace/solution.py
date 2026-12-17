import numpy as np

# for the determinant
def gaussian_elimination(matrix: list[list[float]]) -> tuple[float, float]:
    
    if len(matrix) == 2:
        determinant = (matrix[0][0] * matrix[1][1]) - (matrix[0][1] * matrix[1][0])
        return determinant
    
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
            factor = M[i, k] / M[k, k]

            # clean row i
            M[i] = M[i] - factor * M[k]

    determinant = 1

    for i in range(len(M)):
        for j in range(len(M[i])):
            if i == j:
                determinant = determinant * M[i][j]

    determinant = determinant * sign

    return determinant


def matrix_determinant_and_trace(matrix: list[list[float]]) -> tuple[float, float]:
    """
    Compute the determinant and trace of a square matrix.
    
    Args:
        matrix: A square matrix (n x n) represented as list of lists
    
    Returns:
        Tuple of (determinant, trace)
    """
    trace = 0
    determinant = gaussian_elimination(matrix)

    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            if i == j:
                trace += matrix[i][j]

    return (determinant, trace)
