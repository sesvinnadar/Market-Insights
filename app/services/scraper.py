import snscrape.modules.twitter as sntwitter
import pandas as pd
from datetime import datetime, timedelta

# def scrape_tweets(hashtags, min_tweets=2000):
#     tweets = []
#     since_date = (datetime.now() - timedelta(days=1)).strftime('%Y-%m-%d')

#     for tag in hashtags:
#         query = f'#{tag} since:{since_date}'
#         for i, tweet in enumerate(sntwitter.TwitterSearchScraper(query).get_items()):
#             if i >= min_tweets:
#                 break
#             tweets.append({
#                 'username': tweet.user.username,
#                 'timestamp': tweet.date,
#                 'content': tweet.content,
#                 'retweets': tweet.retweetCount,
#                 'likes': tweet.likeCount,
#                 'replies': tweet.replyCount,
#                 'hashtags': tag,
#                 'mentions': [u.username for u in tweet.mentionedUsers] if tweet.mentionedUsers else []
#             })

#     return pd.DataFrame(tweets)


def scrape_tweets(hashtags: list) -> pd.DataFrame:
    print("Using sample tweets from local file.")
    return pd.read_parquet("app/data/sample_tweets.parquet")

