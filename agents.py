from crewai import Agent, LLM
import google.generativeai as genai
#from tools import tani_tool
import os
from dotenv import load_dotenv
load_dotenv()
GOOGLE_API_KEY=os.getenv('GOOGLE_API_KEY')
#genai.configure(api_key="AIzaSyC0W69n39DBS4EXZezrHO-2Geu5iLZ7zSY")
llm = LLM(
    model="gemini-2.5-flash",
    provider="google",
    api_key=GOOGLE_API_KEY
)
blog_researcher=Agent(
    role='Blog Researcher from Youtube Videos',
    goal='get the relevant video for the topic{topic} from the channel',
    verbose=True,
    memory=False,
    backstory=(
        "Expert in researching and analyzing YouTube videos to extract relevant information on a given topic. Skilled in identifying key insights, summarizing content, and providing actionable recommendations based on video analysis."
    ),
    llm=llm,
    #tools=[tani_tool],
    allow_delegation=True
)

blog_writer=Agent(
    role='Writer',
    goal='Write creative blogs for the topic{topic} from the channel',
    verbose=True,
    memory=False,
    backstory=(
        "Creative and skilled writer with expertise in crafting engaging and informative blogs on a wide range of topics. Proficient in conducting research, organizing information, and presenting it in a compelling and reader-friendly manner."
    ),
    llm=llm,
    #tools=[tani_tool],
    allow_delegation=False
)
