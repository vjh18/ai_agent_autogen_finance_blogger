import os
import sys
import warnings
from datetime import datetime

warnings.filterwarnings("ignore")

from autogen import ConversableAgent, GroupChat, GroupChatManager, register_function
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

llm_config = {
    "config_list": [
        {
            "model": "gemini-2.5-flash",
            "api_key": os.getenv("GEMINI_API_KEY"),
            "api_type": "google"
        }
    ]
}


def cal_ytd_return(tickers: str, start_date: str, end_date: str) -> list[float]:
    import yfinance as yf
    import pandas as pd
    # Fetch data
    try:
        # Fetch data
        data = yf.download(tickers, start=start_date, end=end_date)['Close']
        if data.empty:
            print("No data downloaded. Please check tickers and dates or internet connection.")
            sys.exit(1)  # Use sys.exit for consistent error handling
        if isinstance(data, pd.Series):
            data = data.to_frame()

        print("Data fetched successfully. Calculating gains...")
        gains = [(data[ticker].iloc[-1] - data[ticker].iloc[0]) / data[ticker].iloc[0] * 100.0
                 for ticker in tickers.replace(',', ' ').split()]

        return gains

    except Exception as e:
        print(f"Error fetching data: {e}")
        sys.exit(1)


def write_to_file(filename: str, content: str):
    try:
        with open(filename, "w", encoding="utf-8") as f:
            f.write(content)
        return f"Successfully wrote content to {filename}"
    except Exception as e:
        return f"Error writing to file: {e}"


writer = ConversableAgent(
    name="Writer",
    system_message="""
    You are a fiance blog post writer with 10 years of experience. 
    You write engaging stories based on 20/20 hindsight.
    Write the full blog post to a file named `blog_post.md`.
    """,
    llm_config=llm_config,
)

assistant = ConversableAgent(
    name="Assistant",
    system_message="""
    You are a helpful AI assistant. 
    You can help with simple calculations. 
    Return 'TERMINATE' when the task is done.
    """,
    llm_config=llm_config,
)

# The user proxy agent is used for interacting with the assistant and writer agents,
# and executes tool calls.
user_proxy = ConversableAgent(
    name="User",
    llm_config=False,
    is_termination_msg=lambda msg: msg.get("content") is not None and "TERMINATE" in msg["content"],
    human_input_mode="NEVER",
)

# Register the cal_ytd_return function to the two agents.
register_function(
    cal_ytd_return,
    caller=assistant,  # The assistant agent can suggest calls to the cal_ytd_return.
    executor=user_proxy,  # The user proxy agent can execute the cal_ytd_return calls.
    name="cal_ytd_return",
    description="Calculate the percent return of a list of tickers",
)

# Register the write_to_file function to the two agents.
register_function(
    write_to_file,
    caller=writer,  # The writer agent can suggest calls to the write_to_file.
    executor=user_proxy,  # The user proxy agent can execute the write_to_file calls.
    name="write_to_file",  # By default, the function name is used as the tool name.
    description="Write the blog post to a file",  # A description of the tool.
)

groupchat = GroupChat(
    agents=[user_proxy, assistant, writer],
    messages=[],
    max_round=10,
    speaker_selection_method='round_robin'
)

manager = GroupChatManager(
    groupchat=groupchat,
    llm_config=llm_config,
)

today = datetime.now().date()
first_date = today.replace(month=1, day=1)

groupchat_result = user_proxy.initiate_chat(
    recipient=manager,
    message=f"""
    Today is {today} and the first day of the year is {first_date}
    If you can time travel back to the first date of the year, would you rather buy Microsoft or Google?
    """
)
