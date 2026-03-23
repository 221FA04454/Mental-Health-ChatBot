from transformers import pipeline

# Load model once at the module level for speed
# Singleton pattern to avoid repeated loading
# Model: j-hartmann/emotion-english-distilroberta-base
print("Loading emotion classification model...")
classifier = pipeline("text-classification", model="j-hartmann/emotion-english-distilroberta-base")

# Mapping model labels to specific requirements
EMOTION_MAP = {
    "anger": "angry",
    "joy": "happy",
    "fear": "anxious",
    "sadness": "sad",
    "neutral": "neutral",
    "disgust": "sad",
    "surprise": "neutral"
}

def detect_emotion(text: str) -> dict:
    """
    Detects the primary emotion (sad, happy, angry, anxious, neutral).
    Returns: {"emotion": "...", "confidence": 0.0}
    """
    if not text or not text.strip():
        return {"emotion": "neutral", "confidence": 0.0}

    try:
        results = classifier(text)[0]
        original_label = results['label']
        
        return {
            "emotion": EMOTION_MAP.get(original_label, "neutral"),
            "confidence": round(results['score'], 4)
        }
    except Exception as e:
        print(f"Emotion detection error: {e}")
        return {"emotion": "neutral", "confidence": 0.0}
