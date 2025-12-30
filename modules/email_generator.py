import google.generativeai as genai
from config import GEMINI_API_KEY, GEMINI_MODEL

# Configure Gemini
genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel(GEMINI_MODEL)

def generate_email(name, company, role):
    prompt = f"""
    Write a professional, short, and personalized B2B sales outreach email.

    Recipient:
    Name: {name}
    Company: {company}
    Role: {role}

    Requirements:
    - Friendly but professional
    - Clear value proposition
    - Soft CTA (quick call / reply)
    - Max 120 words
    """

    response = model.generate_content(prompt)
    return response.text.strip()
