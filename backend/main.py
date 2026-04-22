
from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
app=FastAPI(title="Premium Voice AI Agent")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
slots=[{"doctor":"Dr Rao","time":"10:00 AM","free":True},{"doctor":"Dr Meena","time":"11:00 AM","free":True}]
class Req(BaseModel):
    doctor:str=""
    time:str=""
    text:str=""
@app.get("/")
def home():
    return {"status":"running","service":"voice-ai-agent"}
@app.get("/slots")
def get_slots():
    return slots
@app.post("/book")
def book(req:Req):
    for s in slots:
        if s["doctor"]==req.doctor and s["time"]==req.time and s["free"]:
            s["free"]=False
            return {"message":"Appointment booked","slot":s}
    return {"message":"Unavailable. Try another slot"}
@app.post("/voice")
def voice(req:Req):
    t=req.text.lower()
    if "book" in t: return {"reply":"Sure, please choose a doctor and time slot."}
    if "cancel" in t: return {"reply":"Your appointment cancellation has been noted."}
    if "reschedule" in t: return {"reply":"Please share your preferred new time."}
    return {"reply":"Hello, how may I help you today?"}
