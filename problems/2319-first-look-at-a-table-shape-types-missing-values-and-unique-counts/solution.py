import pandas as pd

def first_look(df):
    """ Return (shape, summary) where summary
    has one row per column of df."""
        
    shape = df.shape
        
    dataframe_dictionary = {
        "column": [], "dtype": [], "missing": [],
        "unique": []
        }
    
    for col in df.columns:
        col_name = col
        col_type = str(df[col].dtype)
        col_how_many_missing = df[col].isna().sum()
        col_how_many_unique_values = df[col].nunique()
        
        dataframe_dictionary["column"].append(col_name)
        dataframe_dictionary["dtype"].append(col_type)
        dataframe_dictionary["missing"].append(col_how_many_missing)
        dataframe_dictionary["unique"].append(col_how_many_unique_values)
    
    dataframe_dictionary = pd.DataFrame(dataframe_dictionary)
    
    
    return shape, dataframe_dictionary
