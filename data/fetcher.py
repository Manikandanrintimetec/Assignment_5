import requests
from bs4 import BeautifulSoup

class DataFetcher:
    def fetch_from_url(self, url):
        try:
            response = requests.get(url)
            soup = BeautifulSoup(response.text, "html.parser")

            # Get all paragraph text
            paragraphs = soup.find_all("p")
            text = " ".join([p.get_text() for p in paragraphs])

            return text
        except Exception as e:
            print("Error fetching data:", e)
            return ""