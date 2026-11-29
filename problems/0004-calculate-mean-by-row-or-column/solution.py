import numpy as np

def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:


    if mode == "row":
        means = []
        for i in range(len(matrix)):
            r = 0
            for j in range(len(matrix[i])):
                r += matrix[i][j]

            r = (r / len(matrix[0]))
            means.append(r)
    
    else:
        means = [0.0] * len(matrix[0])

        for i in range(len(matrix)):
            for j in range(len(matrix[i])):
                means[j] += matrix[i][j]

        for i in range(len(means)):
            means[i] = (means[i] / (len(matrix)))

    return means


