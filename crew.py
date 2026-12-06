
from crewai import Crew, Process
from agents import create_agents
from tasks import create_tasks
from tools.search_tool import web_search


def run_market_research(topic):
    if not topic or not topic.strip():
        raise ValueError("Topic must not be empty.")

    topic = topic.strip()

    # Generate search queries dynamically from the user's topic.
    search_queries = [
        f"{topic} market overview and industry trends",
        f"{topic} major companies and competitors",
        f"{topic} recent developments challenges and opportunities"
    ]

    all_results = []

    print("\nRunning web searches...")

    for query in search_queries:
        print(f"\nSearching: {query}")

        result = web_search.run(query)

        if result and not result.startswith("Web search failed"):
            all_results.append(
                f"\nSEARCH QUERY: {query}\n{result}"
            )

    search_results = "\n".join(all_results)

    if not search_results:
        raise RuntimeError(
            "Web search returned no results. "
            "Cannot start research without search evidence."
        )

    print("\nCombined search results:")
    print(search_results)

    # Create agents and pass search results into their tasks.
    researcher, analyst, writer = create_agents()

    tasks = create_tasks(
        topic,
        researcher,
        analyst,
        writer,
        search_results=search_results
    )

    crew = Crew(
        agents=[researcher, analyst, writer],
        tasks=list(tasks),
        process=Process.sequential,
        verbose=True
    )

    return str(crew.kickoff())
