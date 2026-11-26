def match(taste, movie):
    # taste: how much you like each genre [action, romance, horror, comedy]
    # movie: how much of each genre the movie has
    # return one number: how much you'll enjoy it
    liked = 0

    liked += (taste[0] * movie[0])
    liked += (taste[1] * movie[1])
    liked += (taste[2] * movie[2])
    liked += (taste[3] * movie[3])

    return liked