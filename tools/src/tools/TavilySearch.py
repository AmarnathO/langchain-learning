
# inbuilt Tavily serach in langchain
import os 
from dotenv import load_dotenv

from langchain_openrouter import ChatOpenRouter
from langchain.agents import create_agent
from langchain_tavily import TavilySearch

load_dotenv(override=True)


llm = ChatOpenRouter(
    api_key=os.getenv("OPENROUTER_API_KEY"),
     # pyrefly: ignore[bad-argument-type]
    model = os.getenv("MODEL_NAME"),
)

tools_list = [TavilySearch()]

agent = create_agent(
    model = llm,
    tools=tools_list,
    system_prompt=""" You are a job assistent he;p user with his query and output as 
    - Job title
    - Publish Date 
    - Job Url 
    - Location """
)

messages = [{
    "role":"user",
    "content":" Find 3 jobs in Technical Program Manager in Delhi or Noida or Gurugram in india "
}]

response = agent.invoke({
    "messages":messages
})

print(response)