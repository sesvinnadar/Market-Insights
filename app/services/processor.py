import pandas as pd

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    df.drop_duplicates(subset=['content'], inplace=True)
    df['content'] = df['content'].str.replace(r"http\S+", "", regex=True)
    df['content'] = df['content'].str.strip()
    df.dropna(inplace=True)
    return df
