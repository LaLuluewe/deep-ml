import pandas as pd
import numpy as np

def add_order_columns(df, country_names):
    """
    Return a copy of df with
    the columns total, size and country
    added.
    """
    df = df.copy()
    
    df["total"] = df["quantity"] * df["unit_price"]
    
    #  np.where(condition, value_if_true, value_if_false)
    df["size"] = np.where(df["total"] >= 100, "large", "small")
    
    # "Try to map the code to a name; if you can't find it, just use the original code."
    df["country"] = df["country_code"].map(country_names).fillna("Other")
    
    return df