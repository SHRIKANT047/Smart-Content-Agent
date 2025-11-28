import os
from crewai import Agent, Task, Crew, Process
from dotenv import load_dotenv

# 1. Environment variables load karein
load_dotenv()

# DEBUG: Agar .env file nahi chal rahi, to neeche wali line uncomment karke Key paste karein:
# os.environ["GOOGLE_API_KEY"] = "AIzaSyD... (Yaha apni key dalein)"

# 2. Model ka naam set karein (Sabse Zaroori Step)
# "gemini/" prefix batata hai ki ye Google ka model hai
my_llm = "gemini/gemini-2.0-flash"

print("--- Smart Content Generator Agent Initializing ---")

# 3. Agents Define Karna

# Agent 1: Researcher
researcher = Agent(
    role='Senior Content Researcher',
    goal='Diye gaye topic par viral aur accurate trends dhundna',
    backstory="Aap ek expert researcher hain jo YouTube aur Instagram ke latest trends ko samajhte hain.",
    verbose=True,
    allow_delegation=False,
    llm=my_llm  # <--- Yaha humne direct string pass kiya hai
)

# Agent 2: YouTube Scriptwriter
yt_writer = Agent(
    role='YouTube Scriptwriter',
    goal='Research ke base par engaging YouTube video script likhna (Intro, Body, Outro)',
    backstory="Aap ek creative writer hain jo technical topics ko bhi easy aur engaging story mein badal dete hain.",
    verbose=True,
    allow_delegation=False,
    llm=my_llm
)

# Agent 3: Instagram Strategist
insta_guru = Agent(
    role='Instagram Manager',
    goal='YouTube script se viral Reel content aur Hashtags nikalna',
    backstory="Aapko pata hai ki Instagram algorithm kaise kaam karta hai. Aap long content ko short, snappy reels mein convert karte hain.",
    verbose=True,
    allow_delegation=False,
    llm=my_llm
)

# 4. Tasks Define Karna

user_topic = input("Enter the Topic for Content Generation: ")

task1_research = Task(
    description=f"Is topic par deep research karo: '{user_topic}'. Key points, latest news, aur audience interest find karo.",
    agent=researcher,
    expected_output="Ek detailed bullet-point summary topic ke baare mein."
)

task2_script = Task(
    description="Researcher ki report use karke ek 5-minute ka YouTube Video Script likho. Tone energetic honi chahiye.",
    agent=yt_writer,
    expected_output="Full YouTube Script with Hook, Content, and Call to Action.",
    context=[task1_research]
)

task3_insta = Task(
    description="YouTube script ke based par 3 Instagram Reel ideas likho, Captions likho, aur 10 viral hashtags generate karo.",
    agent=insta_guru,
    expected_output="3 Reel Concepts, Captions aur Hashtags ka set.",
    context=[task2_script]
)

# 5. Crew Banana
content_crew = Crew(
    agents=[researcher, yt_writer, insta_guru],
    tasks=[task1_research, task2_script, task3_insta],
    verbose=True,
    process=Process.sequential
)

# 6. Mission Start!
print(f"\nProcessing topic: {user_topic}...\n")
result = content_crew.kickoff()

print("\n################################################")
print("## FINAL GENERATED CONTENT PLAN ##")
print("################################################\n")
print(result)