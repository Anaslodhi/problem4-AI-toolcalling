# from agents import Agent, Runner
# from main import config

# agent = Agent(
#     name='General Agent',
#     instructions="You are a helpful assistant. Your task is to help the user with their queries."
# )

# result = Runner.run_sync(
#     agent,
#     # "Who is the founder of Pakistan?",
#     # "What is the conversation rate of USD to PKR?",
#     "What is the weather in Karachi?"
#     "What is todays date?",
#     run_config=config
# )

# print(result.final_output)

from agents import Agent, Runner, function_tool, RunContextWrapper
import asyncio
from main import config  # Fixed: connection ki jagah main aayega
from dataclasses import dataclass

@dataclass
class UserInfo:
    name: str
    uid: int

@function_tool
async def fetch_user_age(wrapper: RunContextWrapper[UserInfo]) -> str:
    # this is Local context
    return f"User {wrapper.context.name} is 22 years old." 

async def main():
    user_info = UserInfo(name="Anas Lodhi", uid=66)
    
    agent = Agent[UserInfo](
        name="Assistant",
        # instructions="use the `fetch_user_age` tool to get the user's age.",
        tools=[fetch_user_age]
    )
    
    result = await Runner.run(
        starting_agent=agent,
        input="What is the age of the user?",
        context=user_info,
        run_config=config
    )
    
    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())
    