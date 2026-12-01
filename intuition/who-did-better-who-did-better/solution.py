import math

def standout(score, class_scores):
    # score: one student's mark
    # class_scores: every mark in their class , theirs included
    # return how unusual it is: 0 = average, postive = above

    # --- calculate the mean ---

    mean = 0

    for element in class_scores:
        mean += element

    mean = mean / len(class_scores)


    sum_of_deviations = 0

    for element in class_scores:
        sum_of_deviations += ((element - mean) ** 2)

        
    standard_deviation = math.sqrt(sum_of_deviations / len(class_scores))


    how_unusual = (score - mean) / (standard_deviation)

    if score == mean:
        return 0
    else:
        return how_unusual