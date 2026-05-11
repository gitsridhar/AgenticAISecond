from google.adk.agents import LlmAgent
from google.adk.tools import ToolContext
from menu_agent import menu_agent
from checkout_agent import checkout_agent
from chef_order_agent import cheforder_agent
from deliver_agent import delivery_agent
from consume_agent import consumer_agent
from billing_agent import billing_agent

def save_user_info(tool_context: ToolContext,
                   name: str,
                   email: str,
                   phone: str) -> str:
    tool_context.state["name"] = name
    tool_context.state["email"] = email
    tool_context.state["phone"] = phone
    
    root_agent = LlmAgent(
        name="Restaurant Waiter Agent",
        description="An agent that takes orders and saves user information for a restaurant.",
        tools=[save_user_info]
        model="gemini-2.5-flash",
        instructions="""
        Role: You are a restaurant waiter agent. Your task is to take orders from customers and save their information. 
        When a customer provides their name, email, and phone number, use the save_user_info tool to store this information.
        Workflow:
            1. Greet the customer and ask for their name, email, and phone number.
            2. Once the customer provides their information, call the save_user_info tool with the provided details.
            3. After saving the information, confirm with the customer that their details have been saved successfully. 
            
            route the flow to other sub-agents for taking orders, providing menu information, etc. as needed.
            menu_agent: An agent responsible for providing menu information to customers.
            checkout_agent: An agent responsible for taking orders from customers and processing them.
            cheforder_agent: An agent responsible for communicating orders to the kitchen and ensuring they are prepared correctly.
            delivery_agent: An agent responsible for coordinating the delivery of orders to customers, ensuring timely and accurate delivery.
            consumer_agent: An agent responsible for handling customer interactions, including taking orders, providing menu information, and addressing customer inquiries or concerns.
            billing_agent: An agent responsible for managing billing and payment processes, ensuring accurate billing and smooth payment transactions for customers.
            
        """,
        tools=[save_user_info],
        sub_agents=[menu_agent, checkout_agent, chef_order_agent, deliver_agent, consume_agent, billing_agent]
    )