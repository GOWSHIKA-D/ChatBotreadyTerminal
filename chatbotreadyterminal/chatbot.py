import google.generativeai as genai
import os
# Load API key from environment variable
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-2.5-flash")
question = input("Enter your question: ")
response = model.generate_content(
    question + 
    " You are an expert in event planning and organizing events. "
)
print(response.text)