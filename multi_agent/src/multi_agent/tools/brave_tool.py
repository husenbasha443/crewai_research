from crewai.tools import tool
import os
import requests

@tool("brave_search")
def brave_search(topic: str) -> str:
    """
    Searches the web using Brave Search API for the given topic.
    Output is strictly limited to prevent LLM token overflow.
    """
    api_key = os.getenv("BRAVE_API_KEY")
    if not api_key:
        return "BRAVE_API_KEY not found."

    url = "https://api.search.brave.com/res/v1/web/search"
    headers = {
        "Accept": "application/json",
        "X-Subscription-Token": api_key
    }
    params = {
        "q": topic,
        "count": 2  # 🔥 HARD LIMIT results
    }

    response = requests.get(url, headers=headers, params=params, timeout=10)
    data = response.json()

    results = []
    for item in data.get("web", {}).get("results", []):
        title = item.get("title", "").strip()
        desc = item.get("description", "").replace("\n", " ").strip()

        # 🔥 HARD LIMIT description length
        desc = desc[:200]

        results.append(f"{title}: {desc}")

    # 🔥 HARD LIMIT total output
    return "\n\n".join(results)[:700]
