import os 
from fastapi import FastAPI,HTTPException
from dotenv import load_dotenv
import google.generativeai as genai
from model import ChatRequest
from fastapi.middleware.cors import CORSMiddleware

#configure .env
load_dotenv()
#api
API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise RuntimeError("Gemini api key is empty")
# config gemini key
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel("gemini-flash-latest")

#important
app = FastAPI()
#for frontend middleware
app.add_middleware(CORSMiddleware,allow_methods=["*"],allow_origins=["*"])
chat_session = model.start_chat(history=[])
@app.post("/chat")
async def  chatbox(req:ChatRequest):
    try:
        response = chat_session.send_message(req.message)
        if not response:
            raise ValueError("Gemini returns empty response")
        return {"reply":response.text}
    except Exception as e:
        raise HTTPException(status_code=500,detail=str(e))
