import pandas as pd

def clean_nan(df):
    """
    Remplace les valeurs NaN par None.
    None est traduit en NULL par MySQL lors de l'import.
    """
    return df.astype(object).where(pd.notnull(df), None)
