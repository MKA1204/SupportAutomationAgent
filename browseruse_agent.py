import asyncio
from dotenv import load_dotenv

from browser_use import Agent
from browser_use.llm import ChatOpenAI 

load_dotenv()

async def main():
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0,
    )

    # agent = Agent(
    #     task="Go to google.com, search for LangChain documentation, and open the first result.",
    #     llm=llm,
    # )

    agent = Agent(
    task = """
    1. Go to http://localhost:8080
    2. Wait until the login or registration page is fully visible.
    3. If there is a button or link that says 'Create Account' or 'Sign Up', click it.
    4. Fill the form with:
       - Full Name: Kaif
       - Email: kaif@gmail.com
       - Password: StrongPass@123
       - Confirm Password: StrongPass@123
    5. Click the 'Create Account' button.
    6. Wait for confirmation or dashboard page after signup.
    """,
    llm=llm,
)

    await agent.run()

if __name__ == "__main__":
    asyncio.run(main())
