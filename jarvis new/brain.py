# brain.py
import json
import re
from google import genai
from config import API_KEY, SYSTEM_PROMPT

client = genai.Client(api_key=API_KEY)

def think(user_input: str) -> dict:
    try:
        response = client.models.generate_content(
            model="gemini-1.5-flash",
            contents=user_input,
            config={"system_instruction": SYSTEM_PROMPT}
        )

        reply_text = response.text.strip()
        print(f"Gemini raw response: {reply_text}")

        # Extract JSON from response
        json_match = re.search(r'\{.*?\}', reply_text, re.DOTALL)
        if json_match:
            command = json.loads(json_match.group())
            return command
        else:
            return {"action": "say", "message": reply_text}

    except Exception as e:
        print(f"Error: {e}")
        return {"action": "say", "message": "Sorry,brohh I had trouble processing that."}