from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv
import os

load_dotenv()

def get_gemini():
    """Get Gemini model with better rate limiting configuration."""
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.0-flash", 
        google_api_key=os.getenv("GEMINI_API_KEY"), 
        temperature=0,
        # Add rate limiting configuration
        max_retries=3,
        retry_delay=2.0
    )
    
    return llm