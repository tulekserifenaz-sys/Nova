import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import google.generativeai as genai

# !!! ÖNEMLİ: Buradaki tırnak içine kendi Gemini API anahtarını yapıştır !!!
API_KEY = "AIzaSyCrldksAHiTF33gBwbSLCSpIQUJWTaP1ng" 

genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

app = FastAPI()

# HTML arayüzünün bu sunucuya bağlanmasına izin veriyoruz
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    prompt: str

@app.post("/ask")
async def ask_nova(request: ChatRequest):
    try:
        response = model.generate_content(request.prompt)
        return {"reply": response.text}
    except Exception as e:
        return {"reply": f"Hata: {str(e)}"}

if __name__ == "__main__":
    import uvicorn
    print("Nova Sunucusu Başlatılıyor... http://localhost:8000")
    uvicorn.run(app, host="0.0.0.0", port=8000)