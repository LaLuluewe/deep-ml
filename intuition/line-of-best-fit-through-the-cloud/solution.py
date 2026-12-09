import math

def best_slope(xs, ys):
    # xs, ys: the points, point i is (xs[i], ys[i])
    # return the sloep of the line y = slope * x that fits them best
    
    """
    1. For every point, calculate what slope would make 
    the line hit directly
    
    2. Average those slopes.
    
    3. Return that average.
    """
    
    sum_of_slopes = 0
    total_credits = 0
    
    for i in range(len(xs)):
        sum_of_slopes += ((ys[i]/xs[i]) * xs[i] * xs[i])
        
        total_credits += xs[i] * xs[i]
        
    
    sum_of_slopes = sum_of_slopes / total_credits

    return sum_of_slopes
    #pass
