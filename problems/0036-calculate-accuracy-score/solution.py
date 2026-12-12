import numpy as np 

def accuracy_score(y_true, y_pred):
    
    right_predictions = 0

    for i in range(len(y_true)):
        if y_true[i] == y_pred[i]:
            right_predictions += 1

    return right_predictions / len(y_true)
