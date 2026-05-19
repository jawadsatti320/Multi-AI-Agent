# 🤖 Multi-Tool AI Agent with Gradio UI

A production-ready AI agent built with **LangChain + GPT-4o-mini** and a clean **Gradio chat interface**. The agent autonomously decides which tool to use based on your question — web search, calculator, weather, or summarizer. Deployable on **GCP Cloud Run** in one command.

---

## 🚀 Live Demo

> Chat UI running on port 7860 — deploy to GCP and share your live URL here.

---

## ✨ Features

- **Multi-tool reasoning** — agent picks the right tool automatically
- **Web Search** — real-time Google results via Serper API
- **Calculator** — solves any math expression instantly
- **Weather** — live weather for any city worldwide
- **Summarizer** — condenses long text into bullet points
- **Chat memory** — remembers conversation history
- **Gradio UI** — clean, shareable chat interface
- **GCP Cloud Run ready** — Dockerfile included, deploy in minutes

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Agent framework | LangChain (OpenAI Tools Agent) |
| LLM | GPT-4o-mini (OpenAI) |
| UI | Gradio 4.x |
| Web search | Serper API |
| Weather | OpenWeatherMap API |
| Deployment | Docker + GCP Cloud Run |
| Language | Python 3.11 |

---

## 📁 Project Structure

```
multi-tool-ai-agent/
├── agent.py          # LangChain agent + chat history
├── app.py            # Gradio chat interface
├── tools.py          # web_search, calculator, weather, summarizer
├── Dockerfile        # GCP Cloud Run deployment
├── requirements.txt  # Python dependencies
├── .env.example      # API keys template
└── README.md
```

---

## ⚙️ Local Setup

### 1. Clone the repo
```bash
git clone https://github.com/jawadsatti320/multi-tool-ai-agent.git
cd multi-tool-ai-agent
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Set up API keys
```bash
cp .env.example .env
# Edit .env and add your API keys
```

### 4. Run the app
```bash
python app.py
```

Open `http://localhost:7860` in your browser.

---

## ☁️ Deploy to GCP Cloud Run

```bash
# Build Docker image
docker build -t multi-tool-agent .

# Tag for GCP
docker tag multi-tool-agent gcr.io/YOUR_PROJECT_ID/multi-tool-agent

# Push to Container Registry
docker push gcr.io/YOUR_PROJECT_ID/multi-tool-agent

# Deploy to Cloud Run
gcloud run deploy multi-tool-agent \
  --image gcr.io/YOUR_PROJECT_ID/multi-tool-agent \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --port 7860 \
  --set-env-vars OPENAI_API_KEY=your_key,SERPER_API_KEY=your_key
```

---

## 💬 Example Prompts

| Prompt | Tool Used |
|--------|-----------|
| `What is the weather in Karachi?` | Weather |
| `Search: latest AI agent frameworks 2025` | Web Search |
| `Calculate: (1500 * 12) + (200 * 52)` | Calculator |
| `Summarize: [paste long article text]` | Summarizer |
| `What is 15% of 85000 and current USD to PKR rate?` | Calculator + Web Search |

---

## 🔑 API Keys (Free Tiers Available)

| Key | Where to get | Free tier |
|-----|-------------|-----------|
| `OPENAI_API_KEY` | [platform.openai.com](https://platform.openai.com) | $5 free credits |
| `SERPER_API_KEY` | [serper.dev](https://serper.dev) | 2,500 free searches/month |
| `OPENWEATHER_API_KEY` | [openweathermap.org](https://openweathermap.org/api) | 1,000 calls/day free |

---

## 👨‍💻 Author

**Jawad Ahmed** — AI Engineer & ML Specialist
BS Computer Science (AI) — PMAS Rawalpindi | Currently at DEVROLIN

> *Building intelligent systems — from real-time AI agents and multi-channel chatbots to computer vision pipelines.*

---

## 📄 License

MIT License — free to use, modify, and build on.
