import numpy as np

def area_change(matrix):
    # matrix: [[a, b], [c, d]]; the across arrow lands on [a, c]
    # the up arrow on [b, d]
    # return how many times area gets bigger (negative if flipped over)

    new_area = (matrix[0][0] * matrix[1][1]) - (matrix[0][1] * matrix[1][0])

    return new_area

