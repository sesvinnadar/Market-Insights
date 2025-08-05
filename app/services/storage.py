def save_to_parquet(df, filename="app/data/tweets.parquet"):
    df.to_parquet(filename, index=False)
