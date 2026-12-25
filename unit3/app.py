"""Alfred, the gala agent (Unit 3). Assemble him in the TODO."""
import os
import sys

from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))

MODEL_ID = "Qwen/Qwen2.5-Coder-32B-Instruct"  # free HF inference


def build_alfred():
    from smolagents import ToolCallingAgent, DuckDuckGoSearchTool, LiteLLMModel
    from tools import WeatherInfoTool, HubStatsTool
    from retriever import load_guest_dataset
    model = LiteLLMModel(model_id="groq/openai/gpt-oss-120b", api_key=os.getenv("GROQ_API_KEY"))
    return ToolCallingAgent(
        tools=[load_guest_dataset(), WeatherInfoTool(), HubStatsTool(), DuckDuckGoSearchTool()],
        model=model,
    )


if __name__ == "__main__":
    if not os.getenv("GROQ_API_KEY"):
        sys.exit('Set "GROQ_API_KEY" in ../.env first (see README).')
    query = " ".join(sys.argv[1:]) or "Tell me about Lady Ada Lovelace"
    alfred = build_alfred()
    print(alfred.run(query))
    # Try also:
    # - "What's the weather like in Paris tonight? Suitable for fireworks?"
    # - "One guest is from Qwen. Their most popular model?"
    # - "Help me prepare to talk to Dr. Nikola Tesla about wireless energy."
