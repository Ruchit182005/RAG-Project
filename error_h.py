from google import genai
from google.genai import errors
import os

client = genai.Client()

try:
    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents="explain python.",
    )

    print(response.text)

except errors.APIError as e:
    print("API error:", e.code, e.message)
except Exception as e:
    print("Other error:", e)