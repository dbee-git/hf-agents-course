"""Alfred's other tools (Unit 3). Fill the TODOs with tutoring.

Pattern for every smolagents Tool:
    class MyTool(Tool):
        name = "my_tool"
        description = "When should the agent call this?"
        inputs = {"x": {"type": "string", "description": "..."}}
        output_type = "string"
        def forward(self, x: str) -> str: ...
"""

# TODO (Thiphees): WeatherInfoTool
# - name="weather_info", input: location (string)
# - Course version returns dummy weather; better: call Open-Meteo
#   (free, no key): https://api.open-meteo.com/v1/forecast
#   with latitude/longitude for the city, return temp + condition.
import requests
from smolagents import Tool


class WeatherInfoTool(Tool):
    name = "weather_info"
    description = "Use this tool to get current weather for a city, for example to check if fireworks are possible at the gala."
    inputs = {"location": {"type": "string", "description": "City name, for example 'Paris'."}}
    output_type = "string"

    def forward(self, location: str) -> str:
        geo = requests.get(
            "https://geocoding-api.open-meteo.com/v1/search",
            params={"name": location, "count": 1},
            timeout=10,
        ).json()
        if not geo.get("results"):
            return f"Could not find {location}."
        place = geo["results"][0]
        weather = requests.get(
            "https://api.open-meteo.com/v1/forecast",
            params={"latitude": place["latitude"], "longitude": place["longitude"], "current": "temperature_2m,weather_code"},
            timeout=10,
        ).json()["current"]
        return f"Weather in {place['name']}: {weather['temperature_2m']}°C, weather code {weather['weather_code']}."

# TODO (Thiphees): HubStatsTool
# - name="hub_stats", input: author (string, e.g. "Qwen")
# - Use huggingface_hub.HfApi().list_models(author=author,
#   sort="downloads", direction=-1) and return the top model's
#   id + downloads.
from huggingface_hub import HfApi


class HubStatsTool(Tool):
    name = "hub_stats"
    description = "Use this tool to find the most downloaded Hugging Face model by an author or organisation, for example a gala guest's company."
    inputs = {"author": {"type": "string", "description": "Author or organisation name, for example 'Qwen' or 'google'."}}
    output_type = "string"

    def forward(self, author: str) -> str:
        models = list(HfApi().list_models(author=author, sort="downloads", limit=1))
        if not models:
            return f"No models found for {author}."
        top = models[0]
        return f"Most downloaded model by {author}: {top.id} with {top.downloads} downloads."

# Web search: smolagents already ships DuckDuckGoSearchTool.
# In app.py you just import and instantiate it — no TODO there.
