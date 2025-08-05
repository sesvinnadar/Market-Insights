from sklearn.feature_extraction.text import TfidfVectorizer
import pandas as pd

def generate_tfidf_signals(df: pd.DataFrame, max_features=100):
    tfidf = TfidfVectorizer(max_features=max_features, stop_words='english')
    X = tfidf.fit_transform(df['content'])
    feature_names = tfidf.get_feature_names_out()
    tfidf_df = pd.DataFrame(X.toarray(), columns=feature_names)
    return tfidf_df
