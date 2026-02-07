from models.google_gemini import get_model
from langchain.agents import create_agent

def gemini_agent():
    model = create_agent(
        model=get_model()
        )