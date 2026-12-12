
def add_two_numbers(l1, l2):
    # l1 and l2 are lists of digits in 
    # reverse order
    
    l1.reverse()
    l2.reverse()
    
    l1_string = ""
    l2_string = ""
    
    for num in l1:
        l1_string += str(num)
        
    for num in l2:
        l2_string += str(num)
                
    l1_int = int(l1_string)
    l2_int = int(l2_string)
    
    sum_of_lists = l1_int + l2_int
        
    sum_of_lists_string = str(sum_of_lists)
    
    final_list = []
    
    for element in sum_of_lists_string:
        final_list.append(int(element))

    final_list.reverse()
    
    return final_list