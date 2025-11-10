from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field
import requests
from bs4 import BeautifulSoup
import urllib.parse


class WebSearchInput(BaseModel):
    query: str = Field(..., description="Search query")


class WebSearchTool(BaseTool):
    name: str = "Web Search"
    description: str = "Search the web for facts and information"
    args_schema: Type[BaseModel] = WebSearchInput

    def _run(self, query: str) -> str:
        try:
            short_query = " ".join(query.split()[:5])
            
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            search_url = f"https://www.google.com/search?q={urllib.parse.quote(short_query)}"
            response = requests.get(search_url, headers=headers, timeout=5)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            results = []
            for link in soup.find_all('a', href=True):
                href = link['href']
                if href.startswith('/url?q='):
                    try:
                        url = href.split('/url?q=')[1].split('&')[0]
                        text = link.get_text(strip=True)
                        if text and url and 'google.com' not in url and len(text) > 10:
                            results.append(f"{text}: {url}")
                            if len(results) >= 3:
                                break
                    except:
                        pass
            
            return "\n".join(results) if results else f"Search completed for: {short_query}"
        except Exception as e:
            return f"Search attempted for: {query[:50]}"


web_search_tool = WebSearchTool()
