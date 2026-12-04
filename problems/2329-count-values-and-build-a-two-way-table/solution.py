import pandas as pd

def count_plans(df):
    """
    Return (counts per plan, share per plan, plan-by-channel 
    count table).
    
    """
    
    df = df.copy()
    
    counts_per_plan = df["plan"].value_counts()
    share_per_plan = df["plan"].value_counts(normalize=True)
    
    new_df = df.groupby(["plan", "channel"]).size().unstack(fill_value=0)

    
    return counts_per_plan, share_per_plan, new_df
