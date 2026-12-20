import numpy as np
import math

def wrongness(forcast, actual):
    # forecast, actual: temperatures, one per day
    # return how wrong the forecast was (0 = perfect)
    
    how_much_error = 0
    
    for i in range(len(forcast)):
        how_much_error += (abs(forcast[i] - actual[i]) ** 2) 
        
    how_much_error = how_much_error / len(forcast)
    how_much_error = math.sqrt(how_much_error)
    
    return how_much_error
