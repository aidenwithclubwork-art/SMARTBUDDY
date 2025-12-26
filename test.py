import google.generativeai as genai

genai.configure(api_key="AIzaSyCbEl0Y4fsmL4-Ig4hrvrus9SFYCf6jYpw")

model = genai.GenerativeModel("models/gemini-flash-latest")
res = model.generate_content("Vì sao trời mưa?")
print(res.text)
