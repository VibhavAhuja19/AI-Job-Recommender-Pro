import fitz  # PyMuPDF
import os
from dotenv import load_dotenv
from pathlib import Path
from groq import Groq

# Go up one level from src/ to reach mcp/ where .env lives
#load_dotenv(dotenv_path=Path(__file__).resolve().parent.parent / ".env")
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is missing or empty. Check your .env file.")

client = Groq(api_key=GROQ_API_KEY)


def extract_text_from_pdf(uploaded_file):
    doc = fitz.open(stream=uploaded_file.read(), filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text()
    return text


def ask_groq(prompt, max_tokens=1000):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.5,
        max_tokens=max_tokens
    )
    return response.choices[0].message.content