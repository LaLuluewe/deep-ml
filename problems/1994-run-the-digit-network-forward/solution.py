import numpy as np
import math

def sigmoid(a):
    return 1 / (1 + np.exp(-a))

def digit_network_forward(image, weights, biases):
    """
     Run an image through a fully connected sigmoid
    network.

    Returns (output activations rounded to 4 decimals,
    predicted digit).
    """
        
    a = np.array(image).flatten()
        
    for i in range(len(weights)):
        a = sigmoid((np.array(weights[i]) @ (np.array(a))) + np.array(biases[i]))
        
    return np.round(a, 4).tolist(), int(np.argmax(a))
