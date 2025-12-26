# Server AI Chat cho Trẻ Em (Phiên bản Test)

## 🎯 Tính năng

✅ Nhận text (tạm thời chưa cần audio)  
✅ Giao tiếp 2 chiều (chat)  
✅ Có session  
✅ Có log hội thoại  
✅ Có vai trò trẻ em (không trả lời lung tung)  
✅ Code đơn giản – chạy ngay  

## 🛠️ Công nghệ

- Python
- FastAPI
- Google Gemini AI
- Uvicorn

## 📦 Cài đặt

### 1. Cài đặt các thư viện cần thiết:

```bash
pip install -r requirements.txt
```

### 2. Cấu hình API Key:

Mở file `gemini_ai.py` và thay thế `YOUR_API_KEY` bằng API key thật của bạn từ Google AI Studio:

```python
genai.configure(api_key="YOUR_API_KEY")
```

**Lấy API key miễn phí tại:** https://makersuite.google.com/app/apikey

## 🚀 Chạy Server

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Server sẽ chạy tại: http://localhost:8000

## 📝 API Documentation

Sau khi chạy server, truy cập:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 🧪 Test API

### Gửi tin nhắn chat:

**Endpoint:** `POST /chat`

**Request Body:**
```json
{
  "session_id": "child_123",
  "text": "Con chào cô ạ!"
}
```

**Response:**
```json
{
  "reply": "Chào con! Cô rất vui được nói chuyện với con.",
  "logs": [
    {
      "time": "2025-12-13T10:30:00.000000",
      "role": "child",
      "text": "Con chào cô ạ!"
    },
    {
      "time": "2025-12-13T10:30:01.000000",
      "role": "ai",
      "text": "Chào con! Cô rất vui được nói chuyện với con."
    }
  ]
}
```

## 📁 Cấu trúc Project

```
ai_server/
├── main.py           # FastAPI server chính
├── gemini_ai.py      # Tích hợp Gemini AI
├── memory.py         # Quản lý session và log
├── requirements.txt  # Các thư viện cần thiết
└── README.md         # Hướng dẫn này
```

## ⚠️ Lưu ý

- **API Key:** Nhớ thay thế API key thật vào file `gemini_ai.py`
- **Memory:** Hiện tại lưu trên RAM (chỉ để test), khi restart server sẽ mất dữ liệu
- **Production:** Nếu triển khai thật, cần thay RAM bằng Database (MongoDB, PostgreSQL, etc.)
- **Security:** Không commit API key lên Git. Dùng biến môi trường (.env file)

## 🔮 Phát triển tiếp

- [ ] Thêm hỗ trợ audio input/output
- [ ] Lưu trữ vào database thật (MongoDB/PostgreSQL)
- [ ] Thêm authentication
- [ ] Deploy lên cloud (Heroku, Railway, etc.)
- [ ] Thêm rate limiting
- [ ] Thêm monitoring và logging

## 📞 Support

Nếu có vấn đề, kiểm tra:
1. Đã cài đặt đúng các thư viện chưa?
2. API key đã đúng chưa?
3. Đã có kết nối internet chưa? (để gọi Gemini API)

