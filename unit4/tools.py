import os, requests
from dotenv import load_dotenv
from smolagents import Tool

load_dotenv("../.env")
API = "https://agents-course-unit4-scoring.hf.space"

class TavilySearchTool(Tool):
    name = "web_search"
    description = "Search the web for facts. Search at least once unless pure logic/math."
    inputs = {"query": {"type": "string", "description": "search query"}}
    output_type = "string"
    def forward(self, query):
        r = requests.post("https://api.tavily.com/search",
            headers={"Authorization": f"Bearer {os.getenv('TAVILY_API_KEY')}"},
            json={"query": query, "max_results": 5, "search_depth": "basic"},
            timeout=30)
        r.raise_for_status()
        text = "\n".join(f"{x['title']} ({x['url']}): {x['content'][:500]}"
                         for x in r.json().get("results", []))
        return text[:3500] or "No results."

class AttachmentTool(Tool):
    name = "read_attachment"
    description = "Download and read the attached file for a task_id given in the question. Use when question mentions an attached file."
    inputs = {"task_id": {"type": "string", "description": "task_id from question"}}
    output_type = "string"
    def forward(self, task_id):
        r = requests.get(f"{API}/files/{task_id}", timeout=30)
        if r.status_code != 200:
            return f"No attachment ({r.status_code})"
        name = r.headers.get("content-disposition", "")
        if name.endswith(".xlsx\"") or "xlsx" in name:
            import io
            try:
                import openpyxl
                wb = openpyxl.load_workbook(io.BytesIO(r.content), data_only=True)
                rows = []
                for ws in wb.worksheets:
                    for row in ws.iter_rows(values_only=True):
                        rows.append(",".join("" if c is None else str(c) for c in row))
                return "\n".join(rows)[:4000]
            except Exception as e:
                return f"Excel parse failed: {e}"
        try:
            return r.content.decode("utf-8", errors="ignore")[:4000]
        except Exception:
            return "Binary attachment, cannot read as text."