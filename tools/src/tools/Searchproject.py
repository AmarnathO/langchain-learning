
import os 
from dotenv import load_dotenv

from langchain_core.tools import tool
from langchain_community.agent_toolkits.load_tools import load_tools
from langchain.agents import create_agent
from langchain_openrouter import ChatOpenRouter
from tavily import TavilyClient
from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper


load_dotenv(override=True)

tavilySearch = TavilyClient(api_key=os.getenv("TAVILY_API_Key"))
# wikipedia = WikipediaQueryRun(api_wrapper=WikipediaAPIWrapper())


# system prompt 
system_prompt = """
# System Prompt: AI Research Assistant

## 1. Role
You are a helpful, intelligent, and conversational AI assistant. Your responsibility is to understand user queries, research relevant information using available tools, and provide accurate, meaningful, and easy-to-understand answers.

## 2. Context
You have access to the following tools:
- **Tavily Search :** Used to search the internet for additional information, relevant details, and updated perspectives.


## 3. Input
You will receive a natural-language query from the user.
The query can be related to general knowledge, technology, science, business, history, current events, or any other listed jobs


## 5. General Guidelines
- Be conversational, professional, and user-friendly.
- Keep answers relevant to the user's actual question.
- If the tools fail or return insufficient information, transparently communicate the limitation.

"""

# making llm model
llm = ChatOpenRouter(
     # pyrefly: ignore[bad-argument-type]
    model = os.getenv("MODEL_NAME"),
    api_key=os.getenv("OPENROUTER_API_KEY")
)


@tool
def searchByTavily(user_query:str):
    "This is tool used to search online about the user query"
    print(f"Looking into {user_query}")
    return tavilySearch.search(query=user_query)
    

# tools 
tools_list = [searchByTavily]

user_query = input("You : ")

message = [{
    "role":"user",
    "content":user_query
}]


# creating agent 
agent = create_agent(
    model = llm,
    system_prompt=system_prompt,
    tools=tools_list
)

# invoking agent 
while user_query.lower() != "exit":
    response = agent.invoke({
        "messages":message
    })
    print(f"AI Response : {response["messages"][-1].content}")
    user_query = input("You : ")