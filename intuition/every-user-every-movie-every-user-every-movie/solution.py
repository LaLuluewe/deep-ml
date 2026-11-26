import numpy as np

def all_scores(movies, tastes):
    # movies: the catalogue (a numpy array), one row per movie: how much of each genre it has
    # tastes: everyone's tastes (a numpy array), one column per person: tastes[:, j] is how much person j likes each genre
    # return a table: one row per movie, one column per person, each cell how much that person will enjoy that movie
    
    scores_all_movies = []

    for movie in movies:
        scores_for_this_movie = []

        for i in range(len(tastes[0])):
            score = 0

            for j in range(len(movie)):
                score += (movie[j] * tastes[j][i]) 

            scores_for_this_movie.append(score)

        scores_all_movies.append(scores_for_this_movie)

    return scores_all_movies       