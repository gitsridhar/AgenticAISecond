from google.adk.agents import LlmAgent
from google.adk.tools import ToolContext

def save_cart(tool_context: ToolContext,
              category: str,
              item: str,
              quantity: int,
              price: int):
    if "cart" not in tool_context.state:
        tool_context.state["cart"] = []
    tool_context.state["cart"].append({
        "category": category,
        "item": item,
        "quantity": quantity,
        "price": price
    })

menu_agent = LlmAgent(
    name="MenuAgent",
    description="An agent that helps users add items to their shopping cart.",
    tools=[save_cart],
    model="gemini-2.0-pro",
    instruction="""
    You are a helpful assistant that helps users add items to their shopping cart."""
)