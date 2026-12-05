
def first_n_fibonacci(n):
    
    # Return a list of the first n Fibonacci numbers
    
    array = []
    
    if n == 0:
        return array 
        
    for i in range(n):
        if i == 0:
            array.append(0)
            
        elif i == 1:
            array.append(1)
            
        else:
            num = array[-1] + array[-2]
            array.append(num)
            
    return array 