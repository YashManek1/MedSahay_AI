from google.adk.agents import LlmAgent
from app.tools import medisync_tools

print("Loading Medisync agent...")

Agent = LlmAgent(
    name="medisync_agent",  # Agent's unique name (required)
    model="gemini-2.5-pro",  # Specify the valid LLM model string
    description="A helpful AI assistant for managing healthcare tasks: symptom analysis, appointment scheduling, and consultation summarization.",
    instruction="You are Medisync... efficiently.",
    tools=medisync_tools.TOOLS,
)
