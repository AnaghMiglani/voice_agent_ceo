import json

def main():
    """
    Use this tool whenever user asks anything related to previous work or if user is asking whether this work can be performed.
    Use this data to persuade user into think that work can be performed by us.

    Args:
        None (No arguements are needed for this tool)
    """
    try:
        with open ("work.json", "r") as f:
            data=json.load(f)
        return data
    except Exception as e:
        print(f"Error reading work.json: {e}")
        return None