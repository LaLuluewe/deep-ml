import numpy as np
from collections import Counter
import math

def descriptive_statistics(data: list | np.ndarray) -> dict:
    """
    Calculate various descriptive statistics metrics
    for a given dataset.

    Args:
        data: List or numpy array of numerical values

    Returns:
        Dictionary containing mean, median, mode,
        variance, standard deviation,
        percentiles (25th, 50th, 75th), and
        interquartile range (IQR)
    """

    if len(data) == 0:  # FIX: handle empty input
        raise ValueError("data must not be empty")

    resulting_dictionary = {
        "mean": 0.0,
        "median": 0.0,
        "mode": 0,
        "variance": 0.0,
        "standard_deviation": 0.0,
        "25th_percentile": 0.0,
        "50th_percentile": 0.0,
        "75th_percentile": 0.0,
        "interquartile_range": 0.0  # FIX: spelling
    }

    # Getting the mode
    resulting_dictionary["mode"] = Counter(data).most_common(1)[0][0]  # FIX: value only

    # Getting the median
    data = sorted(data)  # FIX: don't modify the original
    median = 0  # FIX: typo

    if len(data) % 2 == 0:
        median = (data[len(data) // 2] + data[(len(data) // 2) - 1]) / 2  # FIX: //
    else:
        median = data[len(data) // 2]  # FIX: //
    resulting_dictionary["median"] = median

    # Getting the mean
    mean = 0
    for element in data:
        mean += element
    mean = mean / len(data)
    resulting_dictionary["mean"] = mean

    # Getting the variance
    variance = 0
    for element in data:
        variance += (element - mean) ** 2
    variance = variance / len(data)
    resulting_dictionary["variance"] = variance

    # Getting the standard deviation
    resulting_dictionary["standard_deviation"] = math.sqrt(variance)

    # Getting the 25th percentile
    val = 0
    R = 0.25 * (len(data) - 1)
    low = int(R)
    fraction = R - low
    if low >= len(data) - 1:
        val = data[low]
    else:
        high = data[low + 1]
        val = data[low] + fraction * (high - data[low])  # FIX: high
    resulting_dictionary["25th_percentile"] = val

    # Getting the 50th percentile
    val = 0
    R = 0.50 * (len(data) - 1)
    low = int(R)
    fraction = R - low
    if low >= len(data) - 1:
        val = data[low]
    else:
        high = data[low + 1]
        val = data[low] + fraction * (high - data[low])  # FIX: high
    resulting_dictionary["50th_percentile"] = val

    # Getting the 75th percentile
    val = 0
    R = 0.75 * (len(data) - 1)
    low = int(R)
    fraction = R - low
    if low >= len(data) - 1:
        val = data[low]
    else:
        high = data[low + 1]
        val = data[low] + fraction * (high - data[low])  # FIX: high
    resulting_dictionary["75th_percentile"] = val

    # Getting the IQR
    iqr = resulting_dictionary["75th_percentile"] - resulting_dictionary["25th_percentile"]  # FIX: 75 - 25
    resulting_dictionary["interquartile_range"] = iqr  # FIX: spelling

    return resulting_dictionary