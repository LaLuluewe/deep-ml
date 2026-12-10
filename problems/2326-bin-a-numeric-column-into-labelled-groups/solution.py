import pandas as pd

def count_by_band(df, edges, labels):
    """
    Return one row per band with the number of 
    ages in [lower, edgte, upper edge]
    """
    
    band = pd.cut(df["age"], bins=edges, labels=labels, right=False)
    counts = band.value_counts().reindex(labels)
    dataframe = pd.DataFrame({"band": labels, "count": counts})
    
    return dataframe
