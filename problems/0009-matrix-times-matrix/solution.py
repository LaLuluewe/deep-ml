import numpy as np

def matrixmul(a:list[list[int|float]], b:list[list[int|float]]) -> list[list[int|float]]:

    c = np.zeros((len(a), len(b[0])))

    if len(a[0]) != len(b):
        return -1

    for i in range(len(a)):
        for j in range(len(a[0])):
            for k in range(len(b)):
                c[i][k] += (a[i][j] * b[j][k])

    return c

