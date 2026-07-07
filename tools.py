from langchain.tools import tool
from tavily import TavilyClient
from dotenv import load_dotenv
from rich import print
import os
import requests
from bs4 import BeautifulSoup

load_dotenv()

tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))


@tool
def web_search(query: str) -> str:
    """Search the web for recent and reliable information on a topic. Returns titles, URLs and snippets."""

    results = tavily.search(query=query, max_results=5, search_depth="advanced")
    
    out = []

    for r in results["results"]:
       out.append(
            f"Title: {r.get('title', 'N/A')}\n"
            f"URL: {r.get('url', 'N/A')}\n"
            f"Snippet: {r.get('content', '')[:300]}\n"
        )
    
    return "\n----\n".join(out)
    
@tool
def scrape_url(url:str)-> str:
    """Scrape and return clean text content from a given URL for deeper reading."""
    try:
        resp = requests.get(
            url, 
            timeout=8, 
            headers={"User-Agent": "Mozilla/5.0"}
        )
        resp.raise_for_status()
        resp.encoding = resp.apparent_encoding

        soup = BeautifulSoup(resp.text, 'html.parser')

        for tag in soup(["script","style","nav","footer"]):
            tag.decompose()
        text = soup.get_text(separator=" ", strip=True)
        return text[:1800]

    except Exception as e:
        return f"Could not scrape URL:{str(e)}"

