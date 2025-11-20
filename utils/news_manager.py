import os
import requests

NEWS_API_KEY = os.environ.get("NEWS_API_KEY")

def get_science_news():
    url = f"https://newsapi.org/v2/top-headlines?category=science&apiKey={NEWS_API_KEY}"
    res = requests.get(url)

    return res.json()

def get_latest_nat_geo():
    url = f"https://newsapi.org/v2/top-headlines?apiKey={NEWS_API_KEY}&sources=national-geographic"

    res = requests.get(url)

    return res.json()