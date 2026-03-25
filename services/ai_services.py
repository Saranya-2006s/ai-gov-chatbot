import requests
from app.config import OPENROUTER_API_KEY, OPENROUTER_URL
def get_ai_response(prompt):
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "openrouter/auto",
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }

    try:
        response = requests.post(OPENROUTER_URL, headers=headers, json=data)
        result = response.json()

        return result['choices'][0]['message']['content']

    except Exception as e:
        return f"AI Error: {str(e)}"