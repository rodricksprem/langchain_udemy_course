import ollama
from langsmith import traceable
MAX_ITERATIONS=10
MODEL="qwen3:1.7b"


@traceable(run_type="tool")
def get_product_price(product:str)->float:
    """Look up the price of a product in the catalog."""
    print(f" >> Executing get_product_price(product='{product})")
    prices={"laptop":1299.99,"headphones":149.95,"keyboard":89.50}
    return prices.get(product,0)


@traceable(run_type="tool")
def apply_discount(price:float,discount_tier:str)->float:
    """Apply a discount tier to a price and return the final price
    Available tiers:bronze, silver, gold."""
    print(f" >> Executing apply_discount_price(price={price},discount_tier={discount_tier})")
    discount_percentages={"bronze":5, "silver":12,"gold":23}
    discount=discount_percentages.get(discount_tier,0)
    return round(price* (1- discount/100),2)

tools_for_llm=[
    {
      "type": "function",
      "function": {
        "name": "get_product_price",
        "description": "Look up the price of a product in the catalog.",
        "parameters": {
          "type": "object",
          "required": ["price","discount_tier"],
          "properties": {
            "discount_tier": {"type": "string", "description": "The Product Name e.g. 'laptop', 'headphones','keyboard"}
          },
          
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "apply_discount",
        "description": "Apply a discount tier to a price and return the final price Available tiers:bronze, silver, gold.",
        "properties": {
                    "price": {"type": "number", "description": "The original price"},
                    "discount_tier": {
                        "type": "string",
                        "description": "The discount tier: 'bronze', 'silver', or 'gold'",
                    },
                  }
                }
    }

  ]

@traceable(name="ollama chat", run_type="llm")
def ollama_chat_traced(messages):
    return ollama.chat(model=MODEL,tools=tools_for_llm,messages=messages)

@traceable(name="ollama agent raw loop")
def run_agent(question:str):
    tools_dict = {
        "get_product_price": get_product_price,
        "apply_discount": apply_discount,
    }
    print(f"Question : {question}")
    print("="*60)
    messages=[
        {
            "role":"system",
            "content":(
        "You are a helpfl shopping assistant."
        "You have access to product catalog tool "
        " and a discount tool.\n\n "
        "STRICT RULES - you must follow these exactly: \n"
        "1. NEVER guess or assume any product price."
        " You MUST call get_product_price first to get the real price.\n"
        "2. Only call apply_discount AFTER you have received "
        "a price from get_product_price. Pass the exact price "
        " returned by get_prodcut_price - do NOT pass a made-up-number. \n"
        "3. NEVER calculate discounts yourself using math. "
        "Always use the apply_discount_tool.\n"
        "4. If the user does not specify a discount tier, "
        "ask them which tier to use - do NOT assume one."
        )
        },
       {
        "role":"user",
        "content":question

       }]
    for iteration in range(1,MAX_ITERATIONS+1):
        print(f"iteration {iteration}")
        response=ollama_chat_traced(messages=messages)
        ai_message=response.message
        tool_calls=ai_message.tool_calls
        if not tool_calls:
                print(f"final answer {response.message}")
                return response.message
        tool_call=tool_calls[0]
        tool_name=tool_call.function.name
        tool_args=tool_call.function.arguments
        print(f" tool selected is {tool_name} with {tool_args}")
        #eval(f"{tool_name(tool_args)}")
        tool_to_use=tools_dict.get(tool_name)
        if tool_to_use is None:
                raise ValueError(f"{tool_name} i not found")
        observation=tool_to_use(**tool_args)
        print(f"tool result is {observation}")
        messages.append(ai_message)
        messages.append(
            {
                "role":"tool",
                "content":str(observation)
        })
    print("ERROR:Max Iterations reached without a final answer")
    return None

if __name__=='__main__':
    print("hello Langchain Agent (.bind_tools)!")
    print()
    result=run_agent("what is the price of laptop after applying a gold discount?")