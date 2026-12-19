
def average_growth(factors):
    # factors: one per year, e.g. [1.5, 0.5] is +50% then -50%
    # return one yearly factor that stands for all the years

    multiplication = 1

    for factor in factors:
        multiplication = factor * multiplication

    multiplication = multiplication ** (1 / len(factors))

    return multiplication
