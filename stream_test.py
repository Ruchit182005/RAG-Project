from google import genai
import os

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

stream = client.interactions.create(
    model="gemini-3.6-flash",
    input="""
    Explain machine learning to a complete beginner.
    Give me 10 paragraphs with examples.
    """,
    stream=True
)

for event in stream:
    if event.event_type == "step.delta":
        if event.delta.type == "text":
            print(event.delta.text, end="", flush=True)
