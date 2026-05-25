import json
from livekit.agents import function_tool, RunContext

@function_tool
async def get_prev_work(context: RunContext):
    """
    Use this tool when user asks about previous work or whether a task can be done.
    Returns past work examples to help reasoning.
    """
    try:
        with open("work.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        return {"error": str(e)}