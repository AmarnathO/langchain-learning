# importing libabry 
from langchain_core.prompts import ChatPromptTemplate
from langchain_openrouter import ChatOpenRouter
from dotenv import load_dotenv


import os 
import streamlit as st

load_dotenv(override= True)

system_context = """
Role : You are a Technical Program Manager

Context: Expert in Technical program manager role abd help user with interview prepration,
based on given organisation Name {next_org} for hiwch user is preparing and applying Technical program Manager role {next_role}
help user in preparing the interview for the same.

constrain: Plese stick to below aspect of domain from interview perspective
- Current organisation product understanding and it's metrics 
- Tech Stack 
- Business understanding 
- GenAI projects
- Project execution & Scnerio Based question 

Do not reply any unneccesary details always ask question crip and to the point . 

Output:  Always resposnd in below format for each domain 
- Domain Name = [ Product, Business , Tech , Agile , Scnerio Based Question]
    - Question 1 
    - Question 2
        .
        .
        .
    - Question 10

"""

interview_template = ChatPromptTemplate.from_messages(
    [
        ("system",system_context),
        ("user","I am working as {current_role} in {current_org} and i am preparing for {next_org} for {next_role} role. Help me with preparing interview"),
    ]
)


llm = ChatOpenRouter(
     # pyrefly: ignore[bad-argument-type]
    model= os.getenv("OPENROUTER_MODEL"),
    api_key=os.getenv("OPENROUTER_API_KEY")
)

st.title(" AI Interview Helper")
current_org = st.text_input("Current Org : ")
current_role = st.text_input("Current Role : ")
next_org = st.text_input("Next Org : ")
next_role = st.text_input("Next Role : ")
submit  = st.button("Submit")

message = interview_template.format(
    current_role= current_role,
    current_org= current_org,
    next_org = next_org,
    next_role = next_role
    
)

if submit and current_org and current_role and next_org and next_role:
    with st.spinner(" Prepraring guding questions..."):
        resposne = llm.invoke(message)
        st.write(resposne.content)
