import google.generativeai as genai

genai.configure(api_key="")

model = genai.GenerativeModel(
    model_name="models/gemini-flash-latest",
    system_instruction="""
    Bạn là AI nói chuyện với trẻ em 3–6 tuổi.
    Nói ngắn gọn, dễ hiểu.
    Không quá 2 câu.
    """
)

def gemini_reply(history: list, text: str):
    try:
        chat = model.start_chat(history=[
            {"role": h["role"], "parts": [h["text"]]}
            for h in history
            if h["role"] in ("user", "model")
        ])
        response = chat.send_message(text)
        return response.text.strip()
    except Exception as e:
        print("Gemini error:", e)
        return "Cô chưa nghe rõ, con nói lại nhé."