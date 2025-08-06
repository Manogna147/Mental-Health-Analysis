import google.generativeai as genai

genai.configure(api_key="YOUR_API_KEY")

def generate_response(prompt):
    model = genai.GenerativeModel(model_name="gemini-2.0-flash")
    try:
        response = model.generate_content(prompt)
        return response.text if hasattr(response, "text") else "I'm here to listen."
    except Exception:
        return "I'm here to listen."
