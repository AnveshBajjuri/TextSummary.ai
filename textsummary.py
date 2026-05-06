import os
from groq import Groq
from dotenv import load_dotenv
import pdfplumber


load_dotenv()

client=Groq(api_key=os.getenv("GROQ_API_KEY"))

def extract_text_pdf(file):
    text=""         #it stote the text from the file
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            text+=page.extract_text() or ""
        return text
    

def summarize_text(input_text):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content":""" "You are a professional summarisation assistant. "
                           "You distil complex documents into clear, accurate, and concise summaries. "
                           "Never add information not present in the original text. "
                           "Avoid filler phrases." """
            },
            {
                "role": "user",
                "content": input_text
            }
        ]
    )

    return response.choices[0].message.content


