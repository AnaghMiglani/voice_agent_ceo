import json
from livekit.agents import function_tool, RunContext

@function_tool()
async def get_previous_work(context: RunContext):
    """
    Use this tool when user asks about previous work or whether a task can be done.
    Returns past work examples to help reasoning.
    Don't hesistate to use this tool, it can be very helpful for the agent to understand what has been done before and what can be done.
    It is also helpful to persuade that our company can do a lot of things
    """
    try:
        with open("work.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        return {"error": str(e)}