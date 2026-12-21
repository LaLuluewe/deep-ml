import math

PI = 3.14159

def power_grid_forecast(consumption_data):
    """
    1) Subtract the daily fluctuation 
    (10 * sin(2pi * i / 10)) from each data point
    
    2) Perform linear regression on the
    detrended data.
    
    3) Predict day 15's base cosumption
    
    4) Add the eday 15 fluctuation back.
    
    5) Round, then add a 5% safety margin (rounded up)
    
    6) Return the final integer
    """
    
    # substracting
    x = 0
    y = 0
    xy = 0 
    x2 = 0
    n = len(consumption_data)
    
    for i in range(len(consumption_data)):
        consumption_data[i] -= 10 * math.sin((2 * PI * (i + 1)) / 10)
        x += (i + 1)
        y += consumption_data[i]
        xy += ((i + 1) * consumption_data[i])
        x2 += ((i + 1) ** 2)
        
    m = ((n * xy) - (x * y)) / ((n * x2) - (x ** 2))
    
    b = (y - (m * x)) / n
    
    base_consumption_for_day_15 = (m * 15) + b
    base_consumption_for_day_15 += 10 * math.sin((2 * PI * (15)) / 10)
    base_consumption_for_day_15 = round(base_consumption_for_day_15)
    base_consumption_for_day_15 = base_consumption_for_day_15 * 1.05
    base_consumption_for_day_15 = math.ceil(base_consumption_for_day_15)
    
    return base_consumption_for_day_15
            