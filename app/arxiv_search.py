import requests
import feedparser

ARXIV_URL = "https://export.arxiv.org/api/query"

def search(topic, max_results=5):
    params = {
        "search_query": f'all:"{topic}" AND (cat:cs.CL OR cat:cs.LG)',   # search titles, abstracts, everything
        "start": 0,
        "max_results": max_results,
    }
    response = requests.get(ARXIV_URL, params=params,timeout=30)
    response.raise_for_status()
    feed = feedparser.parse(response.text)
    return feed.entries                   # a list, one entry per paper

if __name__ == "__main__":
    for paper in search("speculative decoding"):
        print(paper.title)
        print("  authors:", [a.name for a in paper.authors])
        print("  published:", paper.published)
        print("  id:", paper.id)
        print()