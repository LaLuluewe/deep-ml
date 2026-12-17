import numpy as np

def check_inputs(A, k):
    """Raise ValueError for inputs the problem does not allow."""
    # A is empty
    if len(A) == 0:
        raise ValueError

    # square: every row is as long as the number of rows
    for row in A:
        if len(row) != len(A):
            raise ValueError

    # k must be a whole number that is not negative
    if not isinstance(k, int):
        raise ValueError
    if k < 0:
        raise ValueError


def power_by_repeated_multiplication(A, k):
    """
    A^k by multiplying the identity by A, k
    times; list of lists rounded to 4 decimals.
    """
    check_inputs(A, k)

    # create a n x n identity matrix
    identity_matrix = np.eye(len(A))

    for _ in range(k):
        identity_matrix = identity_matrix @ A

    identity_matrix = np.round(identity_matrix, 4)
    identity_matrix = identity_matrix.tolist()

    return identity_matrix


def power_by_eigenbasis(A, k, tol=1e-8):
    """
    A^k has P D^k P^-1 from unit
    eigenvectors;
    ValueError if A is not diagonalizable
    """
    check_inputs(A, k)

    eigenvalues, P = np.linalg.eig(A)
    # if P is invertible
    P = P / np.linalg.norm(P, axis=0)

    determinant_P = np.linalg.det(P)

    magnitude = np.abs(determinant_P)

    if magnitude < tol:
        raise ValueError

    D_k = np.diag(eigenvalues**k)
    P_inverse = np.linalg.inv(P)

    result = (P @ D_k @ P_inverse).real

    result = np.round(result, 4) + 0.0
    result = result.tolist()

    return result


def fibonacci_by_eigenbasis(n):
    """
    F(n) as an int, from the top-right entry
    of [[0, 1], [1, 1]]^n computed through the
    eigenbasis,
    """

    if n == 0:
        return 0

    extracting = power_by_eigenbasis([[0, 1], [1, 1]], n)

    extract = extracting[0][1]

    extract = round(extract)
    extract = int(extract)

    return extract