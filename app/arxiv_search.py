import time
import requests
import feedparser

ARXIV_URL = "https://export.arxiv.org/api/query"
RETRYABLE = (requests.exceptions.ConnectionError, requests.exceptions.Timeout)


def search(topic, max_results=5, attempts=3):
    params = {
        "search_query": f'all:"{topic}" AND (cat:cs.CL OR cat:cs.LG)',
        "start": 0,
        "max_results": max_results,
    }
    for attempt in range(1, attempts + 1):
        try:
            response = requests.get(ARXIV_URL, params=params, timeout=30)
            response.raise_for_status()
            return feedparser.parse(response.text).entries
        except RETRYABLE as e:
            if attempt == attempts:
                raise                                   # out of attempts: let the worker report it
            wait = 5 * attempt                          # 5 s, then 10 s: back off so arXiv can recover
            print(f"  arXiv attempt {attempt} failed ({type(e).__name__}), retrying in {wait}s")
            time.sleep(wait)