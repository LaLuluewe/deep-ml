def average_speed(speeds):
    # speeds: one per leg, im km/h; every leg
    # is the same distance
    
    # return one speed for the whole strip
    
    total_distance = speeds[0] * len(speeds)
    
    #print(f"total distance: {total_distance}")
    
    # total hours...
    time_it_took = 0
    for element in speeds:
        #print(f"element: {speeds[0]} / speed: {element}")
        time_it_took += (speeds[0] / element)
        
    #print(f"time it took: {time_it_took}")
    return total_distance / time_it_took
    