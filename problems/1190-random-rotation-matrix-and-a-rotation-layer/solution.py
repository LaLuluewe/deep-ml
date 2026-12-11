import math

def rotation_layer(X, angle):
    c = math.cos(angle)
    s = math.sin(angle)
    
    R = []
    
    R.append([c, -s])
    
    R.append([s, c])
    
    rotated_matrix = []
    
    for point in X:
        x = point[0]
        y = point[1]
        
        new_x = (R[0][0]) * x + (R[0][1]) * y
        new_y = (R[1][0]) * x + (R[1][1]) * y
        
        new_x = round(new_x, 4)
        new_y = round(new_y, 4)
        
        rotated_matrix.append([new_x, new_y])
    
    
    return rotated_matrix
