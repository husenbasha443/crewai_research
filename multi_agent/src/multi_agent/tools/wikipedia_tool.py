from crewai.tools import tool
import wikipedia

@tool("wikipedia_search")
def wikipedia_search(topic: str) -> str:
    """
    Fetches a short, token-limited Wikipedia summary for a given topic.
    Output is strictly limited to prevent LLM token overflow.
    """
    try:
        wikipedia.set_lang("en")

        summary = wikipedia.summary(topic, sentences=3)
        summary = summary.replace("\n", " ").strip()

        # 🔥 HARD LIMIT total output
        return summary[:500]

    except wikipedia.exceptions.DisambiguationError as e:
        # 🔥 Limit disambiguation noise
        options = ", ".join(e.options[:3])
        return f"Multiple possible meanings: {options}"

    except Exception:
        return "Wikipedia summary not available."
