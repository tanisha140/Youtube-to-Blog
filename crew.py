from crewai import Crew, Process
from agents import blog_researcher, blog_writer
from task import research_task, writing_task

crew = Crew(
    agents=[blog_researcher, blog_writer],
    tasks=[research_task, writing_task],
    process=Process.sequential,
    memory=False,
    cache=False,
    max_rpm=100,
    embedder=None,      
    planning=False
)

result = crew.kickoff(inputs={'topic': 'https://youtu.be/FVkH6kEfG2g?si=2hUcE51Rd63WVTNU'})
print(result)
