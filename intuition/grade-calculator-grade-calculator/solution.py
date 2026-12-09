def final_grade(scores, weights):
    # scores: one per piece of work, e.g. [80, 90, 70]
    # weights: how much each one counts, e.g. [20, 30, 50]
    # return one final grade

    weighted_score = 0
    
    for i in range(len(scores)):
        weighted_score += scores[i] * weights[i]

    weighted_score = weighted_score / sum(weights)

    return weighted_score
