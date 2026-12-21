import math
import numpy as np

def shadow(arrow, direction):
    # arrow, direction: [across, up], e.g. [3, 4] and [1, 0]
    # return how far the arrow's shadow reaches along the direction
    # (negative if it falls backward)
    
    arrow = np.array(arrow)
    direction = np.array(direction)
    
    multiplication = np.dot(arrow, direction)
    
    length = math.sqrt(((direction[0] ** 2) + (direction[1] ** 2)))
    trail = multiplication / length
    
    return trail