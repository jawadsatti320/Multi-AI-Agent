# 🤖 Multi-Tool AI Agent System

> **Author:** Jawad Ahmed — AI / ML Engineer | Computer Vision | LLM Systems

---

## 📌 Overview

Yeh project ek **multi-tool AI agent system** hai jo Python mein bana hua hai. Isme LLMs, APIs, aur automation tools ko ek modular architecture ke zariye integrate kiya gaya hai. Yeh system user queries handle kar sakta hai, tools run kar sakta hai, aur AI agent ke zariye intelligent responses de sakta hai.

---

## 🚀 Features

- 🔹 AI-powered chat responses (LLM-based)
- 🔹 Multi-tool execution support
- 🔹 API integration (OpenAI / custom models)
- 🔹 FastAPI backend server
- 🔹 Gradio UI for interaction
- 🔹 Extensible agent architecture
- 🔹 Naye tools add karna bahut aasaan hai

---

## 🧠 Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.10+ | Core language |
| FastAPI | Backend server |
| Gradio | Frontend UI |
| OpenAI API | LLM integration |
| Uvicorn | ASGI server |
| Pydantic | Data validation |

---

## 📁 Project Structure

```
multi-tool-ai-agent/
│
├── main.py              # FastAPI entry point
├── agent.py             # Core AI agent logic
├── tools/               # Custom tools (calculator, search, etc.)
├── ui.py                # Gradio interface
├── requirements.txt     # Dependencies
└── README.md            # Yeh file
```

---

## ⚙️ Installation

### 1. Clone the project

```bash
git clone https://github.com/your-repo/ai-agent.git
cd ai-agent
```

### 2. Virtual environment banao

```bash
python -m venv venv

# Linux / Mac:
source venv/bin/activate

# Windows:
venv\Scripts\activate
```

### 3. Dependencies install karo

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

`.env` file banao aur yeh add karo:

```
OPENAI_API_KEY=your_api_key_here
```

---

## ▶️ Run the Project

### Backend start karo:

```bash
uvicorn main:app --reload
```

### Gradio UI start karo:

```bash
python ui.py
```

---

## 🛠️ Common Errors & Fixes

### ❌ Error 1: `Client.__init__() got an unexpected keyword argument 'proxies'`

**Wajah:** Naye OpenAI SDK mein `proxies=` argument remove ho gaya hai.

**Fix:** Apne code mein yeh dhundo:

```python
Client(proxies=...)
```

Aur isko replace karo:

```python
from openai import OpenAI
client = OpenAI()
```

---

### ❌ Error 2: `TypeError: argument of type 'bool' is not iterable` (Gradio crash)

**Wajah:** `gradio` aur `gradio_client` ki versions mismatch hain.

**Fix — Option A (Recommended):**

```bash
pip install --upgrade gradio
```

**Fix — Option B (Specific versions):**

```bash
pip uninstall gradio gradio_client -y
pip install gradio==4.44.1 gradio_client==1.3.0
```

Fix karne ke baad server restart karo.

---

## 📌 Future Improvements

- [ ] Agent mein memory add karna (conversation history)
- [ ] Vector database integration (FAISS / Pinecone)
- [ ] Voice assistant support
- [ ] Cloud deployment (AWS / Render / HuggingFace)
- [ ] LangChain / LangGraph upgrade

---

## 👨‍💻 Author

**Jawad Ahmed**  
AI / ML Engineer | Computer Vision | LLM Systems

---

*Agar koi aur help chahiye — full code fix, production-ready setup, ya cloud deployment — bata dena!* 👍# Multi-AI-Agent
