import pandas as pd

def solution(df):
    
    df = df.copy()
    
    filtered = df[df["status"] == "completed"]
    filtered_2 = filtered.groupby("region", as_index=False)["amount"].sum()
    filtered_3 =filtered_2.sort_values("amount", ascending=False).head(10)
    
    return filtered_3
    
