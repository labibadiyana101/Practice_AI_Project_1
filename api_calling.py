from google import genai
import os
from dotenv import load_dotenv
load_dotenv()

api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

def generate_solution(images,prefer):
    prompt = f"Generate the images of code and tell the problem in 100 words and then also give if {prefer} for that code,make sure to add necessary markdown to differentiate different section"
    response = client.models.generate_content(
    model="gemini-3-flash-preview",
    contents=[images,prompt],
    )

    return response.text