import os
from dotenv import load_dotenv
from smolagents import ToolCallingAgent, LiteLLMModel
from tools import TavilySearchTool

load_dotenv("../.env")

ANSWER_INSTRUCTION = (
    "Answer the question. If logic, math or reversed text, answer directly "
    "without searching. Otherwise search at most twice, then immediately "
    "call the final_answer tool with only the bare answer: a number OR "
    "as few words as possible OR a comma-separated list. "
    "Do not call any tool named 'answer'. No explanation."
    "final_answer must be under 10 words. Never explain. If unsure or file missing, guess bare answer."
)

def clean_answer(text):
    return str(text).strip().strip('"').strip()

def build_agent():
    model = LiteLLMModel(model_id="gemini/gemini-3.5-flash-lite",
                         api_key=os.getenv("GEMINI_API_KEY"))
    return ToolCallingAgent(
        tools=[TavilySearchTool()],
        model=model,
        max_steps=5,
    )

def answer(question: str) -> str:
    for attempt in range(2):
        try:
            agent = build_agent()
            return clean_answer(agent.run(ANSWER_INSTRUCTION + "\n\n" + question))
        except Exception as e:
            print(f"Attempt {attempt + 1} failed: {e}")
    return ""