from crewai import Task
from agents import blog_researcher, blog_writer

research_task = Task(
    description=(
        "Identify the video about {topic} from the channel "
        "and extract detailed information."
    ),
    expected_output="Detailed research notes about the video.",
    agent=blog_researcher
)

writing_task = Task(
    description=(
        "Using the research, write a creative 3-paragraph blog "
        "about {topic}."
    ),
    expected_output="Well-structured blog in markdown format.",
    agent=blog_writer,
    output_file="Your-blog.md"
)
