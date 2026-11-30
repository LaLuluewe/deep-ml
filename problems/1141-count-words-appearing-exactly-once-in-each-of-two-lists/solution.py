def count_common_unique(list1, list2):
    counting = 0

    for element in list1:
        count_element_list1 = list1.count(element)

        if count_element_list1 == 1:
            count_another_element = list2.count(element)

            if count_another_element == 1:
                counting += 1
            


    return counting
