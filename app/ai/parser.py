import json


def parse_ai(text: str):

    text = (
        text.replace("```json", "")
            .replace("```", "")
            .strip()
    )

    try:
        return json.loads(text)

    except json.JSONDecodeError:

        return {
            "tool": "none",
            "intent": "CHAT",
            "response": text,
            "data": {}
        }