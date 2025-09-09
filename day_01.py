"""
Challenge: Scrape wikipedia h2 Headers
Use the `requests` and `BeautifulSoup` libraries to fetch the wikipedia page on python (programming language)
"""

import requests
from bs4 import BeautifulSoup

URL = "https://en.wikipedia.org/wiki/Python_(programming_language)"

def get_h2_headers(url):
  headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                      "AppleWebKit/537.36 (KHTML, like Gecko) "
                      "Chrome/123.0.0.0 Safari/537.36"
  }
  try:
    response = requests.get(url, headers=headers,timeout=10)
    response.raise_for_status()
  except requests.RequestException as e:
    print(f"Failed to fetch page: \n {e}")
    return []
  
  soup = BeautifulSoup(response.text, "html.parser")
  h2_tags = soup.find_all("h2")
  print(h2_tags)
  header = []
  for tag in h2_tags:
    header_text = tag.get_text(strip=True)
    if header_text and header_text.lower() != "contents":
      header.append(header_text)
  print(header)


get_h2_headers(URL)