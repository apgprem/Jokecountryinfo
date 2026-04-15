import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

llm=ChatOpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY"),
    temperature=2.0,
    timeout=30

)

def tell_cricket_match_updates():

    try:
        message = llm.invoke("tell be about IPL 2026 match updates")
        return message.content

    except Exception as e:
        return f"Error:{str(e)}"

if __name__ == "__main__":
    print(tell_cricket_match_updates())