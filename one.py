import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

llm=ChatOpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY"),
    temperature=1.5,
    timeout=30

)

def tell_country_info():

    try:
        message = llm.invoke("tell be about Italy")
        return message.content

    except Exception as e:
        return f"Error:{str(e)}"

if __name__ == "__main__":
    print(tell_country_info())