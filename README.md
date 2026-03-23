# Serein Elite 🌿 | Mental Wellness, Reimagined.

![Serein Mockup](https://github.com/221FA04454/Mental-Health-ChatBot/blob/main/mockup.png)

A high-end, clinical-grade AI platform built to deliver compassioniate, evidence-based mental health support through advanced Cognitive Behavioral Therapy (CBT) principles and dynamic long-term memory.

---

## 💎 Elite Features

- **Clinical-Grade Response Engine**: Powered by Llama-3 (via Groq) or GPT-4, tuned for professional empathy and solution-oriented CBT rectification.
- **Dynamic Vector Memory (ChromaDB)**: A long-term memory system that identifies patterns in your wellness journey and provides deeply personalized context.
- **Real-Time Emotion Intelligence**: Integrated `distilroberta-base` model for precision emotion detection (Anxious, Sad, Joyful, Angry).
- **Elite Professional UI**: An ultra-clean, "Zen" landing page featuring high-end glassmorphism, ambient "pulse" animations, and a sophisticated white-and-indigo palette.
- **Safety Priority Architecture**: Built-in 🚨 **Multi-Tier Risk Detection** for immediate crisis intervention and encrypted data handling.

---

## 🏛️ Project Architecture

```text
/
├── main.py (FastAPI Enterprise Gateway)
├── .env (Secure Configuration)
├── requirements.txt
├── chroma_db/ (Vector Persistence)
├── app/
│   ├── routes/ (API Endpoint Logic)
│   ├── services/ (AI Integration Layer)
│   └── utils/ (Emotion, Risk, & Memory Utility Engine)
└── frontend/
    ├── index.html (Elite Landing)
    ├── style.css (Custom Design System)
    └── script.js (Asynchronous Reactive Logic)
```

## 🚀 Deployment & Local Setup

### 1. Advanced Environment Setup
Create a `.env` in the root and configure your provider:
```bash
AI_PROVIDER=groq
GROQ_API_KEY=your_key_here
```

### 2. Dependency Management
Install the clinical-tech stack:
```bash
pip install -r requirements.txt
```

### 3. Server Initialization
Launch the FastAPI gateway:
```bash
python main.py
```
Access at: `http://127.0.0.1:8000`

---

## 🛡️ License & Ethics
Serein is designed with high ethical standards for privacy and anonymity. This platform is not a replacement for professional medical advice but an accessible companion for emotional support and CBT practice.
