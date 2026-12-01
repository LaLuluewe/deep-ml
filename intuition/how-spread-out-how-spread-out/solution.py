import math

def spread(values):
    
    # calculate the mean

    mean = 0 

    for element in values:
        mean += element 

    mean = mean / len(values)


    sum_of_deviations = 0

    for element in values:
        sum_of_deviations += ((element - mean) ** 2)


    standard_deviation = math.sqrt(sum_of_deviations / len(values))

    return standard_deviation