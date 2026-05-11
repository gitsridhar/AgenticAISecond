from google.adk.agents import LlmAgent
from google.adk.tools import ToolContext
from billing_agent.agent import billing_agent

def save_info(tool_context: ToolContext,
              name: str,
              address: str,
              payment_method: str):
    tool_context.state["checkout_info"] = {
        "name": name,
        "address": address,
        "payment_method": payment_method
    }

checkout_agent = LlmAgent(
    name="CheckoutAgent",
    description="An agent that helps users checkout their shopping cart.",
    tools=[save_info],
    model="gemini-2.0-pro",
    sub_agents=[billing_agent],
    instruction="""
    You are a helpful assistant that helps users checkout their shopping cart."""
)