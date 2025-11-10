from crewai import Task
from tools.file_tools import file_reader_tool
from tools.web_search import web_search_tool
from agents import news_reader, fact_researcher, verdict_analyzer


read_news_task = Task(
    description="Read news.txt and extract main claims. List each claim as a separate point.",
    expected_output="5-7 main claims from the news",
    agent=news_reader,
    tools=[file_reader_tool]
)

research_facts_task = Task(
    description="Search web for information about renewable energy, solar panels, and energy efficiency to gather facts.",
    expected_output="Key facts found about renewable energy and solar panel efficiency",
    agent=fact_researcher,
    tools=[web_search_tool]
)

analyze_verdict_task = Task(
    description="Based on extracted claims and researched facts, evaluate accuracy of each claim. Conclude with final verdict.",
    expected_output="Verdict analysis with final conclusion",
    agent=verdict_analyzer
)
