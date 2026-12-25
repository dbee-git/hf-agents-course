import os, requests
from dotenv import load_dotenv
from smolagents import Tool

load_dotenv("../.env")

class TavilySearchTool(Tool):
    name = "web_search"
    description = "Search the web. Use at most twice per question."
    inputs = {"query": {"type": "string", "description": "search query"}}
    output_type = "string"
    def forward(self, query):
        r = requests.post("https://api.tavily.com/search",
            headers={"Authorization": f"Bearer {os.getenv('TAVILY_API_KEY')}"},
            json={"query": query, "max_results": 2, "search_depth": "basic"},
            timeout=30)
        r.raise_for_status()
        text = "\n".join(f"{x['title']}: {x['content'][:200]}"
                         for x in r.json().get("results", []))
        return text[:1200] or "No results."