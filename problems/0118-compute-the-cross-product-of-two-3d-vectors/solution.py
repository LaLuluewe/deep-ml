import numpy as np

def cross_product(a, b):

    r1 = (a[1]* b[2] ) - (a[2]*b[1])
    r2 = (a[2]*b[0]) - (a[0]*b[2])
    r3 = (a[0] * b[1]) - (a[1] * b[0])

    result = []
    result.append(r1)
    result.append(r2)
    result.append(r3)

    return result