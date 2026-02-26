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

    # agent = Agent(
    #     task="""
    #     1. Go to http://localhost:8080
    #     2. Wait until the login page is fully visible.
    #     3. Click the button or link that says 'Create Account' or 'Sign Up'.
    #     4. Wait until the registration form is visible.
    #     5. Fill the form fields carefully:
    #         - Full Name field: Kaif
    #         - Email field: kaif@gmail.com
    #         - Password field: StrongPass@123
    #         - Confirm Password field: StrongPass@123
    #     6. Click the 'Create Account' button once.
    #     7. After clicking, wait for navigation.
    #     8. If redirected to login page again, then log in using:
    #         - Email: kaif@gmail.com
    #         - Password: StrongPass@123
    #     9. The final goal is to reach the authenticated dashboard page.
    #     The task is complete ONLY when the dashboard or main app page is visible.
    #     """,
    #     llm=llm,
    #     headless=False
    # )

    agent = Agent(
        task=f"""
        1. Go to http://localhost:8080.

        2. Wait until the Login page is visible.
            Confirm by seeing input fields labeled 'Email' and 'Password'.
            Do not proceed until both are clearly visible.

        3. On the Login page, find and click the button or link
        that says 'Create Account' or 'Sign Up'.
        Click it only once.

        4. Wait until the registration form is visible.
        Confirm by seeing the 'Full Name' input field.
        Scroll if necessary to bring the form fully into view.

        5. Fill the registration form:
        - Full Name: Kaif
        - Email: kaif@gmail.com
        - Password: StrongPass@123
        - Confirm Password: StrongPass@123

        6. Scroll down if needed.
        Click the 'Create Account' button once to submit.

        7. Wait for automatic redirection to the dashboard.
        The dashboard is confirmed ONLY when the text
        'Generate Forecast' is clearly visible.
        Do not assume success without seeing this text.

        8. On the dashboard:
            - Locate the section labeled 'Select Medicine'.
            - Find the dropdown that currently shows the placeholder text 'Choose a medicine'.
            - Scroll the dropdown into view if needed.
            - Click the dropdown once to expand it.
            - Wait until the list of medicine options becomes visible.
            - If the options are not fully visible, scroll inside the dropdown list.
            - Find the exact visible text 'Amoxicillin 500mg'.
            - Click exactly on 'Amoxicillin 500mg'.
            - Confirm that the dropdown now displays 'Amoxicillin 500mg' instead of 'Choose a medicine'.

            - Locate the text label 'Forecast Duration'.
            - Identify the clickable dropdown box directly below this label
            (the box currently displaying 'Choose duration').

            - Scroll until the dropdown box is fully visible and centered on screen.
            - Click the dropdown once to expand it.
            - Wait until a list or popover of duration options becomes visible.
            Confirm that multiple selectable options are shown.

            - If no options appear:
                - Click the dropdown box one more time.
                - Wait again.

            - Once options are visible:
                - Search for the exact visible text '3 months'.
                - Click exactly on '3 months'.

            - Confirm the dropdown box now displays '3 months'
            instead of 'Choose duration'.

            - If the value did not change, do NOT retry more than once.

        9. Scroll if needed.
            Click the 'Generate Prediction' button once.

        10. After clicking 'Generate Prediction', wait for one of the following outcomes:

            A) Forecast results page appears
            (confirmed by charts, forecast table, or prediction output)

            OR

            B) An Error page appears
            (confirmed by visible text 'Error'
                AND the message 'Failed to fetch forecast data.')

            OR

            C) The Dashboard page appears again
            (confirmed by visible text 'Generate Forecast')

        12. If Forecast results appear:
                - Take a screenshot.
                - Save the screenshot as 'forecast_success.png'.
                - Stop immediately.
                - Mark task as complete.

        13. If Error page appears:
                - Take a screenshot.
                - Save the screenshot as 'forecast_error.png'.
                - DO NOT navigate back.
                - DO NOT retry.
                - Stop immediately.
                - Mark task as complete.

        14. If Dashboard appears again without results:
                - Take a screenshot.
                - Save the screenshot as 'unexpected_dashboard.png'.
                - DO NOT retry forecast.
                - Stop immediately.
                - Mark task as complete.

        Important termination rule:
        - Once any final state (success, error, or dashboard return) is detected,
        the agent MUST stop.
        - The agent must NOT go back to the forecast page.
        - The agent must NOT retry generation.
        """,
        llm=llm,
        headless=False,
        max_steps=20
    )




    await agent.run()

if __name__ == "__main__":
    asyncio.run(main())
