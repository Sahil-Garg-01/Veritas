from crewai import Agent
from crewai import LLM

llm = LLM(
    model="ollama/mistral",
    base_url="http://localhost:11434"
)

news_reader = Agent(
    role="News Reader",
    goal="Extract main claims from the news",
    backstory="Careful reader who identifies key claims in news articles",
    llm=llm,
    verbose=True,
    allow_delegation=False,
    max_iter=1
)

fact_researcher = Agent(
    role="Fact Researcher",
    goal="Search the web for facts related to news claims",
    backstory="Researcher who gathers information from credible sources",
    llm=llm,
    verbose=True,
    allow_delegation=False,
    max_iter=1
)

verdict_analyzer = Agent(
    role="Verdict Analyzer",
    goal="Compare news claims with facts and provide verdict",
    backstory="Analyst who objectively evaluates information accuracy",
    llm=llm,
    verbose=True,
    allow_delegation=False,
    max_iter=1
)
