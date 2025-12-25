from langchain.agents import create_agent
from dotenv import load_dotenv
load_dotenv()
import os
print("ANTHROPIC_API_KEY present:", bool(os.getenv("ANTHROPIC_API_KEY")))


def get_weather(city: str) -> str:
    return f"It's always sunny in {city}!"

agent = create_agent(
    model="claude-sonnet-4-5-20250929",
    tools=[get_weather],
    system_prompt="You are a helpful assistant",
)


agent.invoke(
    {"messages": [{"role": "user", "content": "what is the weather in sf"}]}
)