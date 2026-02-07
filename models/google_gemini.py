from google import genai
import google
from google.genai import types
from dotenv import load_dotenv
import os

def get_model() -> google.genai.chats.Chat:
    load_dotenv()
    api_key = os.getenv("google_genai_api")

    client = genai.Client(api_key=api_key)

    model = client.chats.create(
        model="gemini-2.5-flash", 
        config=types.GenerateContentConfig(
            temperature=0.7
        ))
    
    return model