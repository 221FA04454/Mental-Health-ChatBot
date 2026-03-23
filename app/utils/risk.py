def detect_risk(text: str) -> dict:
    """
    Detects mental health risk based on keyword analysis.
    Returns: {"risk": "low" | "medium" | "high"}
    """
    if not text:
        return {"risk": "low"}

    text_lower = text.lower()

    # 🚨 HIGH RISK: Immediate danger or intent
    high_risk_keywords = [
        "kill myself", "suicide", "end my life", 
        "want to die", "hurt myself", "cutting"
    ]

    # ⚠️ MEDIUM RISK: Emotional distress or hopelessness
    medium_risk_keywords = [
        "hopeless", "worthless", "tired of life", 
        "no reason to live", "cannot go on", "nothing matters"
    ]

    # Check for High Risk first to take precedence
    if any(keyword in text_lower for keyword in high_risk_keywords):
        return {"risk": "high"}

    # Check for Medium Risk
    if any(keyword in text_lower for keyword in medium_risk_keywords):
        return {"risk": "medium"}

    return {"risk": "low"}
