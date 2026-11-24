import os 
from dotenv import load_dotenv
import asyncio


from langchain.chat_models import init_chat_model
from langchain.tools import tool 
from langchain.agents import create_agent
from langchain.messages import HumanMessage, AIMessage , ToolMessage


load_dotenv(override=True)

llm = init_chat_model(
    model = os.getenv("MODEL_NAME"),
    model_provider="openrouter",
    base_url = os.getenv("OPENROUTER_BASE_URL"),
    api_key=os.getenv("OPENROUTER_API_KEY")
)


@tool
async def get_product_price(product_name:str) ->float:
    "This tool look for prices for the product in teh cataloge"
    print(f"Executing get_product_price for product {product_name}")
    await asyncio.sleep(5) # simulating API call
    prices ={"laptop":13290,"mouse":234,"keypad": 92083}
    return prices.get(product_name,0)


@tool
async def apply_discount(price:float, discount_tier: str) -> float:
    "This tool is reponsible for applying the discount Avilable tiers : silver, gold, bronze"
    print(f"Executing aply discount for product")
    discount_percentage = {"bronze":15,"silver":20,"gold":30}
    await asyncio.sleep(2)
    discount = discount_percentage.get(discount_tier,0) 
    return round(price*(1-discount/100),2)


tool_list = [apply_discount,get_product_price]

# create agent 
# pyrefly: ignore[no-matching-overload]
agent = create_agent(
    model =llm,
    tools = tool_list

)

# exceute agent 
async def main():
    message = [{
        "role": "user",
        "content":"Tell me the actual price of laptop and what doscount will be there i have gold coupon "
    }]

    response = await agent.ainvoke({
        "messages":message
    })

    print(response)
    print(response["messages"][-1].content)

asyncio.run(main())