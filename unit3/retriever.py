"""Guest retrieval for Alfred (Unit 3 Agentic RAG).

keyword_search() below is a plain utility (tested). Your job is the
TODO: wrap retrieval as a smolagents Tool the agent can call.
"""

# Small sample so tests run offline. Real run: load the course dataset
# "agents-course/unit3-invitees" with datasets.load_dataset (see TODO).
SAMPLE_GUESTS = [
    {"name": "Lady Ada Lovelace", "relation": "old friend",
     "description": "Mathematician, first computer programmer, worked on the Analytical Engine.",
     "email": "ada.lovelace@example.com"},
    {"name": "Dr. Nikola Tesla", "relation": "old friend from university",
     "description": "Inventor, wireless energy transmission, passionate about pigeons.",
     "email": "nikola.tesla@example.com"},
    {"name": "Marie Curie", "relation": "research colleague",
     "description": "Physicist and chemist, research on radioactivity.",
     "email": "marie.curie@example.com"},
]


def keyword_search(query: str, guests: list[dict], top_k: int = 3) -> list[dict]:
    """Rank guests by how many query words appear in their record."""
    words = {w.strip(".,?'\"").lower() for w in query.split() if len(w) > 2}
    scored = []
    for guest in guests:
        text = " ".join(str(v) for v in guest.values()).lower()
        score = sum(1 for w in words if w in text)
        if score:
            scored.append((score, guest))
    scored.sort(key=lambda pair: pair[0], reverse=True)
    return [guest for _, guest in scored[:top_k]]


# TODO (Thiphees): build the guest-info tool.
# 1. from smolagents import Tool
# 2. class GuestInfoTool(Tool): name="guest_info_retriever",
#    description explaining WHEN the agent should call it,
#    inputs={"query": {"type": "string", "description": "..."}},
#    output_type="string"
# 3. forward(self, query): return formatted matches from keyword_search
#    (start with SAMPLE_GUESTS; then load agents-course/unit3-invitees).
# 4. def load_guest_dataset(): return GuestInfoTool()
from smolagents import Tool


class GuestInfoTool(Tool):
    name = "guest_info_retriever"
    description = "Use this tool to find information about gala guests, like their background, relation to the host, and contact details."
    inputs = {"query": {"type": "string", "description": "The guest name or topic to search for, for example 'Ada Lovelace' or 'radioactivity'."}}
    output_type = "string"
    def forward(self, query: str) -> str:
        matches = keyword_search(query, SAMPLE_GUESTS)
        if not matches:
            return "No matching guest found."
        return "\n".join(
            f"{g['name']} ({g['relation']}): {g['description']} Email: {g['email']}"
            for g in matches
        )

def load_guest_dataset():
    return GuestInfoTool()
