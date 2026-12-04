import math

def single_neuron_model(features: list[list[float]], labels: list[int], weights: list[float], bias: float) -> (list[float], float):
    # Your code here
    
    probabilities = []
    
    for i in range(len(features)):
        total_sum_features = 0
        for j in range(len(features[i])):
            total_sum_features += features[i][j] * weights[j]
        
        total_sum_features += bias
        
        apply_sigmoid = (1 / (1 + (math.e ** (-total_sum_features))))
        
        probabilities.append(apply_sigmoid)
        
    mse = 0
    
    for i in range(len(probabilities)):
        mse += ((labels[i] - probabilities[i]) ** 2)
    
    mse = mse / len(labels)
    
    return probabilities, mse
