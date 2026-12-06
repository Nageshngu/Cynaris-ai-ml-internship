
from datetime import date
from crewai import Task


def create_tasks(topic, researcher, analyst, writer,search_results=""):
    current_date = date.today().isoformat()

    # Check whether the researcher has a search tool attached.
    search_enabled = bool(getattr(researcher, "tools", []))

    if search_enabled:
        research_rule = """
        Use the available search tool to find information.
        Include only sources actually retrieved through the tool.
        Record the exact source title, publisher, publication date
        (if available), and URL returned by the search.
        """
    else:
        research_rule = """
        IMPORTANT: No live web-search tool is available.
        Do not pretend that you searched the internet.
        Do not invent source titles, publishers, dates, URLs,
        statistics, or recent developments.
        Clearly label claims that cannot be verified.
        State that external source verification is required.
        """

    research = Task(
        description=f"""
        Research the market topic: {topic}.

        Research date: {current_date}
                Search results collected before the crew started:

        {search_results}

        Treat these as leads, not verified facts. Do not claim
        that a source or statistic is verified just because it
        appears in a search snippet. Identify weak or irrelevant
        sources and disclose any claims that need further checking.

        Define the market scope and geography strictly according
        to the topic. Do not expand into unrelated countries or regions.

        Cover:
        1. Market overview
        2. Customer segments
        3. Demand drivers
        4. Major competitors
        5. Recent developments
        6. Challenges and barriers

        {research_rule}

        Additional rules:
        - Never fabricate facts, figures, or citations.
        - Distinguish verified information from assumptions.
        - If evidence is unavailable, explicitly say so.
        - Prefer recent and credible evidence where available.
        """,
        expected_output="""
        A structured research evidence brief containing:
        - Market scope and geography
        - Market overview
        - Customer segments and demand drivers
        - Competitor information
        - Developments and challenges
        - Source titles and exact URLs, if actually retrieved
        - Evidence gaps and unverified claims
        """,
        agent=researcher
    )

    analysis = Task(
        description=f"""
        Analyse the research brief for {topic}.

        Use the Researcher's findings as your primary evidence.

        Cover:
        1. Important market trends
        2. Customer needs
        3. Competitor positioning
        4. Market opportunities
        5. Threats and risks
        6. SWOT analysis:
           - Strengths
           - Weaknesses
           - Opportunities
           - Threats
        7. Strategic implications

        Rules:
        - Do not invent statistics or competitor facts.
        - Do not introduce unsupported market claims.
        - Explain when a conclusion is an inference rather than
          a directly verified fact.
        - Identify limitations in the available evidence.
        """,
        expected_output="""
        An analytical brief with market trends, customer needs,
        competitor comparison, a complete SWOT analysis,
        opportunities, risks, strategic implications and limitations.
        """,
        agent=analyst,
        context=[research]
    )

    writing = Task(
        description=f"""
        Write a professional Markdown market research report
        about: {topic}.

        Report date: {current_date}

        Use the Researcher's evidence and the Analyst's conclusions.

        Include these sections in order:
        1. Title
        2. Report date
        3. Executive summary
        4. Objectives
        5. Market scope and geography
        6. Research methodology
        7. Market overview
        8. Customer segments
        9. Competitor analysis
        10. Market trends
        11. SWOT analysis
        12. Opportunities
        13. Risks and challenges
        14. Strategic recommendations
        15. Limitations
        16. References

        Strict requirements:
        - Use the report date supplied above. Do not invent another date.
        - Do not invent statistics, facts, sources, or URLs.
        - Include only references present in the research evidence.
        - If no external search was performed, clearly disclose this
          in the methodology and limitations.
        - Label unverified claims and assumptions.
        - Do not present recommendations as established facts.
        - Avoid repeating the same information across sections.
        - Keep the report focused on the requested geography.
        - If a section lacks sufficient evidence, disclose the gap.
        """,
        expected_output="""
        A complete, well-organized Markdown market research report
        with a correct report date, a complete SWOT analysis,
        evidence-based analysis, limitations and genuine references.
        """,
        agent=writer,
        context=[research, analysis]
    )

    return research, analysis, writing
