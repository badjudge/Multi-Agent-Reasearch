from langchain.tools import tool
import requests
import os
from bs4 import BeautifulSoup
from tavily import TavilyClient
from dotenv import load_dotenv
from rich import print
load_dotenv()

tavily=TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
@tool
def web_search(query:str)->str:
    """tool to search the web for any event"""
    results=tavily.search(query=query,max_results=5)
    out=[]
    for r in results["results"]:
        out.append(
            f"Tittle:{r["title"]}\n URL:{r["url"]}\n\n Content:{r["content"]}\r"
        )
    return out

@tool
def scrape_web(url: str) -> str:

   """scrape and return clean text from the site u need"""
   try:
     headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
     response = requests.get(url, headers=headers)
     soup = BeautifulSoup(response.text, 'html.parser')

# Remove unwanted tags
     for tag in soup(['script', 'style', 'nav', 'footer', 'header']):
       tag.decompose()

# Extract clean text
     text = soup.get_text(separator=' ', strip=True)
     return text[:5000] # Limiting size for processing
   except Exception as e:
    return f"Error scraping {url}: {e}"
print(scrape_web.invoke("https://www.ndtv.com/india-news/after-high-drama-at-kolkata-counting-centres-cops-ban-large-gatherings-11435218"))
#print(web_search.invoke("recent news about west bengal elections"))
