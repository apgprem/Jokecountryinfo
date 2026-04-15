import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# Load environment variables from .env
load_dotenv()

# Initialize Langchain LLM with Llama.cpp server
llm = ChatOpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY"),
    temperature=1.2,
    timeout=30
)

def tell_joke():
    """Tell a joke using LangChain"""
    try:
        message = llm.invoke("Tell me a short, funny European joke in one sentence")
        return message.content
    except Exception as e:
        return f"Error: {str(e)}"



if __name__ == "__main__":
    print(tell_joke())
