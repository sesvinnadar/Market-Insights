# Market Insights - Twitter Sentiment Analysis

## Overview

This project simulates data collection and analysis for real-time market intelligence by generating dummy Twitter data focused on Indian stock market discussions.  
*Note: Real-time scraping was not implemented; dummy data is used to demonstrate pipeline and analysis.*

## Project Structure

app/
├── data/ # Data files (e.g., sample_tweets.parquet)
├── routes/
│ └── tasks.py # API endpoints and routing
├── services/
│ ├── analysis.py # Data analysis logic
│ ├── processor.py # Data cleaning, processing
│ ├── scraper.py # Scraping logic (dummy data generator in this case)
│ └── storage.py # Data storage & retrieval utilities
├── utils/
│ └── generate_sample_tweets.py # Dummy tweet data generator script
├── main.py # FastAPI application entrypoint
venv/ # Python virtual environment
requirements.txt # Dependencies list


## Setup Instructions
1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd MARKET_INSIGHTS

2. Create and activate a virtual environment:
python -m venv venv
source venv/bin/activate   
   # On Windows use: venv\Scripts\activate
3. Install dependencies:
pip install -r requirements.txt

4. Generate dummy tweet data:
python app/utils/generate_sample_tweets.py

5. Run the FastAPI app:
uvicorn app.main:app --reload

6. Access API endpoints via browser or Postman at:
http://localhost:8000/docs



