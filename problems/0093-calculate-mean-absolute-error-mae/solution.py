import numpy as np

def mae(y_true, y_pred):
    """
    Calculate Mean Absolute Error between
    the two arrays.
    
    Parameters:
        y_true (numpy.ndarray): Array of
        the true values
        
        y_pred (numpy.ndarray): Array of 
        predicted values
        
    Returns:
        float: Mean Absolute Error
        
    """
    
    # Your code here 
    
    total_error = 0.0
    
    y_true = y_true.flatten()
    y_pred = y_pred.flatten()
    
    for i in range(len(y_true)):
        total_error += abs(y_true[i] - y_pred[i])
    
    return total_error / len(y_true)