import pandas as pd
from datetime import datetime, timedelta
import random

# Sample hashtags and usernames
hashtags = ['nifty50', 'stockmarket', 'finance', 'sensex', 'banknifty', 'trading', 'comoddities', 'equity', 'options','ipo']
usernames = ['@user1', '@traderjoe', '@finexpert', '@marketwatch', '@nirmala_s', '@financewithsesvin']

def create_dummy_tweets(num=5000):
    data = []
    for i in range(num):
        tweet = {
            'id': i,
            'date': datetime.now() - timedelta(minutes=i*15),
            'content': f"This is a dummy tweet about {random.choice(hashtags)} and investing. Market is {'up' if i % 2 == 0 else 'down'} today!",
            'username': random.choice(usernames),
            'hashtag': random.choice(hashtags),
        }
        data.append(tweet)
    return pd.DataFrame(data)

# Generate and save as .parquet
df = create_dummy_tweets()
df.to_parquet("data/sample_tweets.parquet", index=False)
print("sample_tweets.parquet created with", len(df), "rows")
