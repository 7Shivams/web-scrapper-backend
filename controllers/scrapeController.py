import requests
from bs4 import BeautifulSoup
import urllib.robotparser
from urllib.parse import urlparse

def can_scrape(url, user_agent="*"):
    parsed_url = urlparse(url)
    print ("parsed_url", parsed_url)
    base_url = f"{parsed_url.scheme}://{parsed_url.netloc}/robots.txt"
    print ("base_url", base_url)
    rp = urllib.robotparser.RobotFileParser()
    rp.set_url(base_url)
    print ("rp", rp)

    try:
        rp.read()
    except Exception as e:
        return False  

    return rp.can_fetch(user_agent, url)


def scrape_data():
    url = "https://news.ycombinator.com/"
    print ("url", url)  
    if not can_scrape(url):
        return {"error": "Scraping not allowed by robots.txt"}

    try:
        response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
        print ("response", response)
        soup = BeautifulSoup(response.text, "html.parser")
        print ("soup", soup)

        headlines = []
        for item in soup.select(".titleline a")[:10]:
            headlines.append(item.get_text())

        return {"headlines": headlines}

    except Exception as e:
        return {"error": str(e)}
