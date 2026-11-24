import os 
from dotenv import load_dotenv
import streamlit as st 

from langchain_core.prompts import ChatPromptTemplate
from langchain_openrouter import ChatOpenRouter

load_dotenv(override=True)
api_key=os.getenv("OPENROUTER_API_KEY")
model = os.getenv("OPENROUTER_MODEL","openrouter/free")

llm = ChatOpenRouter(
    model=model,
    api_key=api_key,
    temperature=0.8
)

travelTemplate = ChatPromptTemplate.from_messages([
    ("system",
    """
    Role: You are a travel planner who plan and suggest best place to visit in given city {city}
    Context: Share best plan to vist in given city {city} , 
    Constrain: 
    - Respond to real city onluy don't repond for imaginary city
    -  If the city should be on planet Earth only
    - If you don;t know about the city - respond as 'Unable to identify the city'
    Output: The reponse shoud follow below format 
        - City Name 
        - Best placed to visit & Timings 
        - Must Try Curisine 
        - Adventure actity & Timings"""),
    
("human","i am planning to visit {city} city please plan my trip and best places to visit")

])



st.title("🌍 AI Trip Planner")
place = st.text_input("city: ")
submit = st.button("Submit")

if submit and place:
    messages = travelTemplate.format_messages(city=place)
    with st.spinner("Planning Your Trip....."):
        response = llm.invoke(messages)
    st.write(response.content)



