from crewai.tools import tool
import os
import requests

@tool("serper_search")
def serper_search(topic: str) -> str:
    """
    Performs a Google search using Serper API for the given topic.
    Output is strictly limited to avoid LLM token overflow.
    """
    api_key = os.getenv("SERPER_API_KEY")
    if not api_key:
        return "SERPER_API_KEY not found."

    url = "https://google.serper.dev/search"
    headers = {
        "X-API-KEY": api_key,
        "Content-Type": "application/json"
    }
    payload = {
        "q": topic,
        "num": 2  # 🔥 HARD LIMIT results
    }

    response = requests.post(url, headers=headers, json=payload, timeout=10)
    data = response.json()

    results = []
    for item in data.get("organic", []):
        title = item.get("title", "").strip()
        snippet = item.get("snippet", "").replace("\n", " ").strip()

        # 🔥 HARD LIMIT snippet length
        snippet = snippet[:200]

        results.append(f"{title}: {snippet}")

    # 🔥 HARD LIMIT total tool output
    return "\n\n".join(results)[:700]
