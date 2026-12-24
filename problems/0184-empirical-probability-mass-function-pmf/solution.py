def empirical_pmf(samples):
    """
    Given an iterable of integer samples, return a list of (value, probability)
    pairs sorted by value ascending.
    """

    samples.sort()
    unique_samples = set(samples)

    answers = []

    for number in sorted(unique_samples):
        answers.append((number, float(samples.count(number) / len(samples))))

    return answers
