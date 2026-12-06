
from ddgs import DDGS
from crewai.tools import tool


@tool("Web Search")
def web_search(query: str) -> str:
    """
    Search the web for market research information.
    Returns search-result titles, URLs and snippets.
    Use short, specific queries.
    """

    try:
        results = DDGS().text(
            query,
            max_results=5,
            backend="all"
        )

        if not results:
            return "No search results found. Try a shorter query."

        output = []

        for index, result in enumerate(results, start=1):
            title = result.get("title", "Unknown title")
            url = result.get("href", "")
            snippet = result.get("body", "")

            output.append(
                f"Result {index}\n"
                f"Title: {title}\n"
                f"URL: {url}\n"
                f"Snippet: {snippet[:400]}\n"
            )

        return "\n".join(output)

    except Exception as error:
        return (
            "Web search failed. Do not invent search results. "
            f"Error: {type(error).__name__}: {error}"
        )


def build_search_tools():
    return [web_search]
