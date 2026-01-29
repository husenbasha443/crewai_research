from crewai.tools import tool
import arxiv

@tool("arxiv_search")
def arxiv_search(topic: str) -> str:
    """
    Fetches recent research papers from arXiv related to the topic.
    Output is strictly limited to avoid LLM token overflow.
    """
    search = arxiv.Search(
        query=topic,
        max_results=2,  # 🔥 HARD LIMIT papers
        sort_by=arxiv.SortCriterion.SubmittedDate
    )

    results = []
    for paper in search.results():
        summary = paper.summary.replace("\n", " ").strip()

        # 🔥 HARD LIMIT summary length
        summary = summary[:400]

        results.append(
            f"Title: {paper.title}\nSummary: {summary}"
        )

    # 🔥 HARD LIMIT total tool output
    return "\n\n".join(results)[:900]
