from google.adk.agents import Agent

root_agent = Agent(
    name="ticket_classifier_agent",
    model="gemini-1.5-flash",
    description="Classifies support tickets into High, Medium, or Low priority.",
    instruction="""
Classify support tickets into:
High, Medium, or Low
"""
)