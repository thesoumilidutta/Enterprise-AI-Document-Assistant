
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY not found in .env file"
    )

client = genai.Client(
    api_key=API_KEY
)


def generate_answer(question, context):

    prompt = f"""
You are an Enterprise AI Document Assistant.

Answer the user's question using ONLY the information
provided in the document context below.

If the answer is not present in the document, say:

"The answer could not be found in the uploaded document."

Do not invent or assume information.

DOCUMENT CONTEXT:
{context}

USER QUESTION:
{question}

Provide a clear and concise answer.
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text

