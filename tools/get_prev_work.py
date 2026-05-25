import json

def main():
    try:
        with open ("work.json", "r") as f:
            data=json.load(f)
        return data
    except Exception as e:
        print(f"Error reading work.json: {e}")
        return None