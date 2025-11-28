import streamlit as st
from crewai import Agent, Task, Crew, Process
from dotenv import load_dotenv
import os

# 1. Environment Load (API Key)
load_dotenv()

# Page Config (Tab ka naam aur icon)
st.set_page_config(page_title="Smart Content Agent", page_icon="🤖", layout="wide")

# Custom CSS (Thoda styling look achha karne ke liye)
st.markdown("""
    <style>
    .stButton>button {
        width: 100%;
        background-color: #FF4B4B;
        color: white;
    }
    .success-box {
        padding: 10px;
        background-color: #d4edda;
        color: #155724;
        border-radius: 5px;
    }
    </style>
    """, unsafe_allow_html=True)

# 2. Title and Sidebar
st.title("🤖 Smart Content Generator Agent")
st.subheader("YouTube Script + Instagram Reels Strategy")

with st.sidebar:
    st.header("⚙️ Settings")
    st.info("Ye Agent Google Gemini aur CrewAI ka use karke viral content plan banata hai.")
    st.divider()
    st.write("Built by Shrikant for AI Intensive Capstone")

# 3. Agents Setup Function (Taki UI fast load ho)
def create_crew(topic):
    # Model Define
    my_llm = "gemini/gemini-2.0-flash"

    # --- Agents ---
    researcher = Agent(
        role='Senior Content Researcher',
        goal='Find viral and accurate trends',
        backstory="Expert researcher for YouTube & Instagram trends.",
        verbose=True,
        allow_delegation=False,
        llm=my_llm
    )

    yt_writer = Agent(
        role='YouTube Scriptwriter',
        goal='Write engaging video scripts',
        backstory="Creative writer transforming technical topics into stories.",
        verbose=True,
        allow_delegation=False,
        llm=my_llm
    )

    insta_guru = Agent(
        role='Instagram Manager',
        goal='Create viral Reel ideas from scripts',
        backstory="Instagram algorithm expert.",
        verbose=True,
        allow_delegation=False,
        llm=my_llm
    )

    # --- Tasks ---
    task1 = Task(
        description=f"Deep research on: '{topic}'. Find key points & latest news.",
        agent=researcher,
        expected_output="Detailed bullet points."
    )

    task2 = Task(
        description="Write a 5-minute YouTube Script (Intro, Body, Outro) based on research.",
        agent=yt_writer,
        expected_output="Full Script.",
        context=[task1]
    )

    task3 = Task(
        description="Create 3 Instagram Reel ideas & hashtags based on the script.",
        agent=insta_guru,
        expected_output="Reel ideas and Hashtags.",
        context=[task2]
    )

    # --- Crew ---
    crew = Crew(
        agents=[researcher, yt_writer, insta_guru],
        tasks=[task1, task2, task3],
        process=Process.sequential
    )
    
    return crew

# 4. Main UI Input
topic = st.text_input("Enter your Topic:", placeholder="Ex: Future of Web Development with AI")

# 5. Button Click Action
if st.button("🚀 Generate Content Strategy"):
    if topic:
        with st.spinner('🤖 Agents kaam kar rahe hain... (Isme 1-2 minute lag sakte hain)'):
            try:
                # Crew create aur run karein
                my_crew = create_crew(topic)
                result = my_crew.kickoff()
                
                st.success("✅ Content Plan Taiyar hai!")
                
                # Result Show karein
                st.markdown("### 📝 Final Strategy")
                st.markdown(result)
                
                # Download Button
                st.download_button(
                    label="📥 Download Content Plan",
                    data=str(result),
                    file_name=f"{topic}_content_plan.txt",
                    mime="text/plain"
                )
                
            except Exception as e:
                st.error(f"Kuch gadbad ho gayi: {e}")
    else:
        st.warning("Kripya pehle koi topic likhein!")