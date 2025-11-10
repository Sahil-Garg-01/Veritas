from crewai import Crew, Process
from agents import news_reader, fact_researcher, verdict_analyzer
from tasks import read_news_task, research_facts_task, analyze_verdict_task


news_verification_crew = Crew(
    agents=[news_reader, fact_researcher, verdict_analyzer],
    tasks=[read_news_task, research_facts_task, analyze_verdict_task],
    process=Process.sequential,
    verbose=False,
    memory=False,
    cache=False
)
