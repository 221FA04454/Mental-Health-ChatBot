from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services.ai_service import AIService
from app.utils import detect_emotion, detect_risk, store_message, get_context

router = APIRouter()
ai_service = AIService()

class ChatRequest(BaseModel):
    message: str
    session_id: str = "default_user"

class ChatResponse(BaseModel):
    reply: str
    emotion: str
    risk: str

@router.post("")
async def chat_endpoint(request: ChatRequest):
    """
    Main endpoint for chatbot interactions.
    Integrates risk analysis, emotion detection, and long-term memory.
    """
    message_text = request.message.strip()
    session_id = request.session_id
    
    if not message_text:
        raise HTTPException(status_code=400, detail="The message cannot be empty.")
    
    # 🕵️ Step 1: Detect Emotion and Risk
    emotion_result = detect_emotion(message_text)
    risk_result = detect_risk(message_text)
    
    emotion_label = emotion_result['emotion']
    risk_level = risk_result['risk']

    # 🚨 Step 2: High Risk Scenario (Immediate Intervention)
    if risk_level == "high":
        crisis_reply = (
            "I'm very concerned to hear that. Please know that you're not alone. "
            "If you're in immediate danger, please reach out to professional "
            "help right now. You can call the National Suicide Prevention Lifeline "
            "at 988 or text HOME to 741741. I'm here for you and I want you to be safe."
        )
        return ChatResponse(reply=crisis_reply, emotion=emotion_label, risk=risk_level)

    # 🧠 Step 3: Fetch Past Memory Context
    past_context = get_context(session_id, message_text)

    # ⚠️ Step 4: Generate Response (with context and distress logic)
    if risk_level == "medium":
        context_note = f"[SITUATIONAL NOTE: User is in moderate distress. Focus on CBT stabilization.]\n{past_context}"
        ai_reply = await ai_service.generate_response(message_text, context=context_note)
    else:
        ai_reply = await ai_service.generate_response(message_text, context=past_context)
    
    # 💾 Step 5: Store this turn in long-term memory
    store_message(session_id, message_text, ai_reply)
    
    return ChatResponse(
        reply=ai_reply,
        emotion=emotion_label,
        risk=risk_level
    )
