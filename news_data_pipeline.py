import requests
from bs4 import BeautifulSoup
import json

def scrape_practice_news(url):
    """
    Demonstrates clean data extraction and normalization.
    """
    headers = {'User-Agent': 'Mozilla/5.0'}
    response = requests.get(url, headers=headers)
    
    if response.status_code != 200:
        return "Failed to retrieve data"

    soup = BeautifulSoup(response.content, 'html.parser')
    articles = []

    # Logic: Find all headline tags (assuming standard 'h2' or 'h3' structures)
    for item in soup.find_all(['h2', 'h3'], limit=10):
        title = item.get_text(strip=True)
        link = item.find('a')['href'] if item.find('a') else "No Link"
        
        if title:
            articles.append({"title": title, "link": link})

    return json.dumps(articles, indent=4)

# Example usage for portfolio proof
# print(scrape_practice_news("https://news.ycombinator.com/"))
