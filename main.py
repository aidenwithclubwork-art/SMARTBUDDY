from fastapi import FastAPI
from schemas import ChatRequest
from mand_data import MANDS
from matcher import match_mand
from session import get_session, next_mand
from memory import log
from gemini import gemini_reply

app = FastAPI(title="ESP32 Hybrid Learning Server")

@app.get("/")
def root():
    return {"status": "ok", "docs": "/docs"}


@app.post("/chat")
def chat(req: ChatRequest):
    session = get_session(req.session_id)
    log(session, "user", req.text)

    mode = req.mode.upper()

    # =========================
    # MODE CHAT – GEMINI 100%
    # =========================
    if mode == "CHAT":
        reply = gemini_reply(session["history"], req.text)
        action = "chat"
        log(session, "model", reply)
        return {
            "mode": "CHAT",
            "reply": reply,
            "action": action
        }

    # =========================
    # MODE LEARNING – DATA + GEMINI
    # =========================

    # Học hết bài
    if session["mand_index"] >= len(MANDS):
        reply = "Con học xong rồi. Mình nói chuyện nhé."
        action = "learning_done"
        log(session, "model", reply)
        return {
            "mode": "LEARNING",
            "reply": reply,
            "action": action
        }

    mand = MANDS[session["mand_index"]]
    result = match_mand(req.text, mand)

    # ---------
    # ĐÚNG
    # ---------
    if result == "CORRECT":
        reply = mand["reward"]
        action = mand["action"]
        next_mand(session)

    # ----------------
    # ĐÚNG 1 PHẦN
    # ----------------
    elif result == "PARTIAL":
        reply = f"Giỏi lắm. Con nói đầy đủ là '{mand['target']}'."
        action = "prompt_again"

    # ----------------
    # SAI / NGOÀI LỀ
    # ----------------
    else:
        # 1️⃣ Gemini trả lời để giữ hứng thú
        gemini_text = gemini_reply(session["history"], req.text)

        # 2️⃣ Nhắc quay lại bài học
        retry_prompt = f" Giờ con thử nói lại từ '{mand['target']}' nhé."

        reply = gemini_text + retry_prompt
        action = "retry_current"

    log(session, "model", reply)

    return {
        "mode": "LEARNING",
        "current_mand": session["mand_index"] + 1,
        "reply": reply,
        "action": action
    }
