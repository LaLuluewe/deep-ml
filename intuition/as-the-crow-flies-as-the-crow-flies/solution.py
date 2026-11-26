import math 

def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    far = 0
    if len(a) == 3:
        far = math.sqrt(((a[0] - b[0]) ** 2) + ((a[1] - b[1]) ** 2) + ((a[2] - b[2]) ** 2))
    else:
        far = math.sqrt(((a[0] - b[0]) ** 2) + ((a[1] - b[1]) ** 2))
    return far 
