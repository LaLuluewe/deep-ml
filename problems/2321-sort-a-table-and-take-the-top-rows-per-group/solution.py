import pandas as pd

def top_products_per_store(df, n):
    """
    Return each store's n best-selling
    products, sorted as described
    """
    
    # First sorting by store, A to Z	
    # then by each sstore, by units largerst first
    # then when two products of the same tore have the same 'unn'
    
    new_df = df.sort_values(["store", "units", "product"], ascending=[True, False, True]).groupby("store").head(n)
    
    return new_df
    
