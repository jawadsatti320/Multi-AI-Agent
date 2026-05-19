import os
import requests
from langchain.tools import tool

@tool
def web_search(query: str) -> str:
    """Search the web for current information about any topic."""
    api_key = os.getenv("SERPER_API_KEY")  
    if not api_key:
        return "Web search unavailable: SERPER_API_KEY not set."
    headers = {"X-API-KEY": api_key, "Content-Type": "application/json"}
    payload = {"q": query, "num": 3}
    try:
        res = requests.post("https://google.serper.dev/search", headers=headers, json=payload, timeout=10)
        data = res.json()
        results = data.get("organic", [])
        if not results:
            return "No results found."
        output = []
        for r in results[:3]:
            output.append(f"- {r.get('title')}: {r.get('snippet')} ({r.get('link')})")
        return "\n".join(output)
    except Exception as e:
        return f"Search error: {str(e)}"

@tool
def calculator(expression: str) -> str:
    """Evaluate a mathematical expression. Example: '2 + 2 * 10 / 5'"""
    try:
        allowed = set("0123456789+-*/()., ")
        if not all(c in allowed for c in expression):
            return "Invalid characters in expression."
        result = eval(expression, {"__builtins__": {}})
        return f"Result: {result}"
    except Exception as e:
        return f"Calculation error: {str(e)}"

@tool
def weather(city: str) -> str:
    """Get current weather for a city. Example: 'Karachi' or 'London'"""
    api_key = os.getenv("OPENWEATHER_API_KEY")
    if not api_key:
        return "Weather unavailable: OPENWEATHER_API_KEY not set."
    try:
        url = (
            "http://api.openweathermap.org/data/2.5/weather"
            "?q=" + city +
            "&appid=" + api_key +
            "&units=metric"
        )
        res = requests.get(url, timeout=10)
        data = res.json()
        if data.get("cod") != 200:
            return f"City not found: {city}"
        desc = data["weather"][0]["description"]
        temp = data["main"]["temp"]
        feels = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        return f"Weather in {city}: {desc}, {temp}°C (feels like {feels}°C), humidity {humidity}%"
    except Exception as e:
        return f"Weather error: {str(e)}"

@tool
def summarizer(text: str) -> str:
    """Summarize a long piece of text into key bullet points."""
    sentences = text.strip().split(". ")
    if len(sentences) <= 3:
        return text
    key = sentences[:3]
    return "Summary:\n" + "\n".join(f"- {s.strip()}." for s in key if s.strip())

ALL_TOOLS = [web_search, calculator, weather, summarizer]