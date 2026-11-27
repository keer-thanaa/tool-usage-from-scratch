import pandas as pd
import ollama
df = pd.read_csv(r'C:\Users\Keerthanaa\Desktop\tool-usage\products.csv')
def lookup_price(name: str) -> int:
    """
    Look up the price of a product in the local product dataset.

    Args:
        name: The name of the product.

    Returns:
        The price of the product.
    """
    return df[df['Product'] == name]['Price'].iloc[0]
def lookup_category(name: str) -> int:
    """
    Lookup up the category of a product in the local product dataset.

    Args:
       name : The name of the product.
    
    Returns:
       The category of the product.
    """
    return df[df['Product'] == name]['Category'].iloc[0]
model = 'llama3.2:latest'
message = [
    {
        "role": "system",
        "content": """
        You are a helpful store assistant.

        You have access to two tools:

        1. lookup_price:
           Retrieves the price of a product from the store's database.

        2. lookup_category:
           Retrieves the category of a product from the store's database.

        Instructions:

        - If the customer asks about the price of a product,
          call the lookup_price tool.

        - If the customer asks about the category of a product,
          call the lookup_category tool.

        - If the customer asks for both the price and category
          of a product, call both tools.

        - If the customer asks a general question or greets you,
          respond normally without calling any tool.

        - Once the tool returns its result, use that result
          to answer the customer in a natural and helpful sentence.

        - Never guess or invent product information.
        - If a product is not found, inform the customer politely.
        """
    },
    {
        "role": "user",
        "content": "What is the category of Mouse?"
    }
]
response = ollama.chat(
    model=model,
    messages=message,
    tools=[lookup_price,lookup_category])
name = response.message.tool_calls[0].function.name
arguments = response.message.tool_calls[0].function.arguments
if name == 'lookup_price':
    name1 = arguments['name']
    print(lookup_price(name1))
elif name == 'lookup_category':
    name1 = arguments['name']
    print(lookup_category(name1))