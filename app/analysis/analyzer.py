import os
import google.generativeai as genai
from .prompts import STRUCTURED_PROMPT

# configure Gemini
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel("gemini-1.5-flash")

def generate_analysis(context):
    prompt = f"""
    Context:
    {context}

    {STRUCTURED_PROMPT}
    """

    response = model.generate_content(prompt)
    return response.text