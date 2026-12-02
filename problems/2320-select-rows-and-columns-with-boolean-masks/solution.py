import pandas as pd

def select_orders(df, countries, low, high):
    """
    Return order_id, country,
    amount for the orders that pass 
    the rule.
    """
    
    country_mask = df["country"].isin(countries)
    
    # if its between the values
    value_mask = ((df["amount"] >= low) & (df["amount"] <= high)) | (df["vip"] == True)
    
    resulting_mask = country_mask & value_mask
    
    return df[resulting_mask][["order_id", "country", "amount"]]
      
