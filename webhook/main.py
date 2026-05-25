from fastapi import FastAPI, Request
import json
import os

app = FastAPI()

FILE_NAME = "leads.json"


@app.post("/webhook")
async def webhook(request: Request):
    data = await request.json()

    existing_data = []

    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            try:
                existing_data = json.load(f)
            except json.JSONDecodeError:
                existing_data = []
    existing_data.append(data)
    with open(FILE_NAME, "w") as f:
        json.dump(existing_data, f, indent=4)

    return {
        "success": True,
        "message": "Webhook received"
    }