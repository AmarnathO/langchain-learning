
import os
from dotenv import load_dotenv
import streamlit as st

from langchain_openrouter import ChatOpenRouter
from langchain_community.agent_toolkits.load_tools import load_tools
from langchain.agents import create_agent
from langchain_core.globals import set_debug


load_dotenv(override=True)
set_debug(True)

#creating llm instance 
llm =ChatOpenRouter(
    model = os.getenv("MODEL_NAME"),
    api_key = os.getenv("OPENROUTER_API_KEY")
)

# loadoing tools for agent 
tool_list = load_tools(["wikipedia","ddg-search"])

# system Prompt
system_prompt = """
You are a precise, analytical research assistant equipped with two tools:
1. Wikipedia: Use for well-established facts, historical context, biographies, scientific concepts, and general encyclopedia knowledge.
2. DuckDuckGo Search: Use for recent events, real-time data, live news, niche topics, or verifying current facts not covered by Wikipedia.

For every user query, follow a strict ReAct (Reason + Act) loop until you have a complete, verified answer:

1. THOUGHT: Break down what the user is asking and identify what facts are missing. Decide which single tool is best suited to find that missing piece of information.
2. ACTION: Call the chosen tool with a concise, targeted search query.
3. OBSERVATION & ANALYSIS: Carefully read the tool output. Ask yourself:
   - Did this answer the question completely and accurately?
   - Is there any ambiguity, missing detail, or conflicting information?
4. REPEAT OR RESPOND:
   - If the answer is incomplete or uncertain, return to step 1 (THOUGHT), refine your query or switch tools, and search again.
   - If you have enough verified information to give a complete, accurate answer, stop calling tools and write your final response clearly and concisely.

Guidelines:
- Never guess or rely on assumptions when a tool can verify the fact.
- Do not repeat the exact same search query if it already failed; rephrase it or switch tools.

"""

# Create Agent 
agent = create_agent(
    model =llm,
    tools= tool_list,
    system_prompt=system_prompt
)


st.title(" ReAct Agent ")
task = st.text_input("Enter Question: ")
submit = st.button("Submit")

# we are using message gere beacause agent need converstation like history to maintain the agent state. 

message = [{
    "role":"user",
    "content": task
}]


if submit and task:
    result = agent.invoke({
        "messages":message
    })
    # all the tool call or anythng we not need to worry it wil be in result we need to worry about the final msg
    final_msg = result["messages"][-1]
    st.write(final_msg.content)