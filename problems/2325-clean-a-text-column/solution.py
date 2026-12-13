import pandas as pd

def clean_products(df, keyword):
    """
    Split label into a tidy category and name,
    then keep rows whose name contains keyword.
    """
    df = df.copy()
    
    pieces = df["label"].str.split(":", expand=True)
    category = pieces[0].str.strip().str.lower()
    #print(category)
    
    name = pieces[1].str.replace("_", " ").str.strip().str.title()
    #print(name)
    
    mask = name.str.contains(keyword, case=False)
    
    table = pd.DataFrame({
    "sku": df["sku"],
    "category": category,
    "name": name,
    })
    
    return table[mask]
