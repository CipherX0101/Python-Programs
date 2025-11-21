import json

def load_json(text: str):
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return {"error": "Invalid JSON format"}
    
