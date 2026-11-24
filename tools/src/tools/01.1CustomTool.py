
import os 
from dotenv import load_dotenv

from langchain_core.tools import tool
from pydantic import BaseModel,Field
from langchain.agents import create_agent
from langchain_openrouter import ChatOpenRouter

load_dotenv(override=True)

class BankingUtility(BaseModel):
    customer_id: str = Field(description="customer Id")
    transaction_id : str = Field(description="transcation id")

class FetchBalance(BaseModel):
    customer_id: str = Field(description="customer Id")

class CalculateEmI(BaseModel):
    principal: int = Field(description="Loan principal Amount")
    interest:int = Field(description="interest")
    tenure: int = Field(description="Loan Tenure")

class LoanEligiblity(BaseModel):
    customer_id: str = Field(description="customer Id")
    monthly_income: int = Field(description="monthly Salary")


@tool(args_schema=FetchBalance)
def get_account_balance(customer_id):
    "This is to fetch the customer account balance"
    return (f"{customer_id} balance is : 3000")


@tool(args_schema=BankingUtility)
def get_transaction_status(transaction_id):
    "This is to see transcation status "
    return (f"{transaction_id} is Success ")
    


@tool(args_schema=CalculateEmI) 
def calculate_emi(principal, interest_rate, tenure):
    "This is to calculate EMI"
    emi = (principal*tenure*interest_rate)/100
    return  emi


@tool(args_schema=BankingUtility)
def get_customer_details(customer_id):
    "This is to fetch cutimer details"
    return f" Hello {customer_id}"


@tool(args_schema=LoanEligiblity)
def get_loan_eligibility(customer_id, monthly_income):
    "This is to check eligblity of customer for loan"
    if monthly_income > 100000:
        return f"{customer_id} Eligiblity : Pass"
    else:
        return f"{customer_id} Eligiblity Fail"


llm = ChatOpenRouter(
    api_key=os.getenv("OPENROUTER_API_KEY"),
     # pyrefly: ignore[bad-argument-type]
    model= os.getenv("MODEL_NAME")

)

toolList = [get_account_balance,calculate_emi,get_customer_details,get_loan_eligibility,get_transaction_status]

llm_with_tool = llm.bind_tools(toolList)
# ----------------------------------------------------------------------

# # tool mapping 
# tool_mapping = {
#     "get_account_balance": get_account_balance,
#     "get_transaction_status":get_transaction_status,
#    "get_customer_details" : get_customer_details,
#    "get_loan_eligibility": get_loan_eligibility
# }

# Using llm to select the tool and tool will be call internally not by llm
    # result = llm_with_tool.invoke("What's my account balance my customer id is CX102932 ")

    # for tool_call in result.tool_calls:
    #     tool = tool_mapping[result.tool_calls[0]['name']]
    #     tool_ouput = tool.invoke(result.tool_calls[0]['args'])

    # print(tool_ouput)

# ----------------------------------------------------------------------

agent = create_agent(
    model=llm,
    tools=toolList
)

message = [{
    "role":"user",
    "content":"My monthly salary is 200000, will i get loan of 100000 ? and my customer iD is CX8792094"
}]

result = agent.invoke({
    "messages":message
})

final_response = result["messages"][-1].content
print(final_response)
