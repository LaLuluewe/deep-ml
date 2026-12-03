import pandas as pd

def solution(df):
    
    df = df.copy()
    
    # df.groupby("column_to_group").column_to_calculate.method()
    df["group_avg"] = df.groupby("group")["value"].transform("mean")
    
    return df