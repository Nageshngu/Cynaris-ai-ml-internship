from crewai import Agent
from config import get_llm_model
from tools.search_tool import build_search_tools

def create_agents():
    tools = build_search_tools()
    common = {"verbose": True, "allow_delegation": False}
    researcher = Agent(
        role="Market Researcher",
        goal="Gather accurate, relevant and traceable market information.",
        backstory="A careful researcher who identifies market scope, customers, competitors, trends and source URLs. Separates verified facts from assumptions.",
        tools=tools, llm=get_llm_model(), **common
    )
    analyst = Agent(
        role="Market Analyst",
        goal="Turn research evidence into balanced market insights.",
        backstory="A strategy analyst skilled in competitor analysis, trends, SWOT, customer needs, opportunities and risk assessment. Never invents statistics.",
        llm=get_llm_model(), **common
    )
    writer = Agent(
        role="Research Report Writer",
        goal="Produce a clear, professional market research report.",
        backstory="An experienced business writer who preserves caveats, cites source URLs and distinguishes evidence from recommendations.",
        llm=get_llm_model(), **common
    )
    return researcher, analyst, writer
