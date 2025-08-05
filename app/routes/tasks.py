from fastapi import APIRouter
from app.services import scraper, processor, storage, analysis
import pandas as pd

router = APIRouter()

@router.get("/scrape")
def scrape_and_save():
    hashtags = ['nifty50', 'sensex', 'intraday', 'banknifty']
    df = scraper.scrape_tweets(hashtags)
    df = processor.clean_data(df)
    storage.save_to_parquet(df)
    return {"message": f"{len(df)} tweets scraped and saved."}

@router.get("/analyze")
def analyze_data():
    df = pd.read_parquet("app/data/tweets.parquet")
    signals_df = analysis.generate_tfidf_signals(df)
    signals_df.to_csv("app/data/signals.csv", index=False)
    return {"message": f"Signals generated. Shape: {signals_df.shape}"}
