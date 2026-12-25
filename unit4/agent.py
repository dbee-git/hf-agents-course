import os
from dotenv import load_dotenv
from smolagents import ToolCallingAgent, LiteLLMModel, VisitWebpageTool, PythonInterpreterTool
from tools import TavilySearchTool, AttachmentTool

load_dotenv("../.env")

ANSWER_INSTRUCTION = (
    "Answer the question. If it mentions an attached file, first call "
    "read_attachment with the task_id given. If logic/math/table, use "
    "python_interpreter to compute. Otherwise web_search, and visit_webpage "
    "on the best result if snippets are unclear. Then call final_answer with "
    "only the bare answer: a number OR as few words as possible OR a "
    "comma-separated list. Under 10 words. Never explain. If unsure, guess."
)

def clean_answer(text):
    return str(text).strip().strip('"').strip()

def build_agent():
    model = LiteLLMModel(model_id="gemini/gemini-3.5-flash-lite",
                         api_key=os.getenv("GEMINI_API_KEY"))
    return ToolCallingAgent(
        tools=[TavilySearchTool(), VisitWebpageTool(),
               PythonInterpreterTool(), AttachmentTool()],
        model=model,
        max_steps=8,
    )

def answer(question: str) -> str:
    for attempt in range(2):
        try:
            agent = build_agent()
            return clean_answer(agent.run(ANSWER_INSTRUCTION + "\n\n" + question))
        except Exception as e:
            print(f"Attempt {attempt + 1} failed: {e}")
    return ""