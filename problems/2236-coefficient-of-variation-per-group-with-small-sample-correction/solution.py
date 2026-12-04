import numpy as np

def grouped_cv(values, groups):
    """
    Return {group: bias-corrected coefficient of varition
    or None}. 
    """
    
    boxes = {} # empty post office
    
    for values, groups in zip(values, groups):
        if groups not in boxes: #no mailbox yet?
            boxes[groups] = [] # create an empty one
            
        boxes[groups].append(values) # put the item inside
    
    for groups, values in boxes.items():		
        # Turn this group's list into a NumPy array, so math can apply to every value at once
        x = np.array(values)
        
        if len(boxes[groups]) < 2 or np.mean(x) == 0:
            boxes[groups] = None
            continue # skip this group and go to the next
        else: 
            # substract the group's mean from each value (how far each one is from average)
            diffs = x - np.mean(x)
            
            # square each difference, so negatives don't cancel out positives
            squares = diffs ** 2
            
            # add all the values into a single number 
            total = np.sum(squares)
            
            # divide by (number of values - 1) to get the sample variance
            variance = total / (len(x) - 1)
            
            # take the square root to get the sample standard deviation, in the original units
            s = np.sqrt(variance)
            
            # regular CV = standard deviation  divided by the absolute value of the mean
            cv = s / np.abs(np.mean(x))

            # count the values then apply the  small-sample correction
            n = len(x)
            cv_star = (1 + 1 / (4 * n)) * cv
            
            # Convert s to a regular Python float and save it under this group's label
            boxes[groups] = float(cv_star)
        
    return boxes