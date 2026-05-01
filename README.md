# local-ai-agent-system
This project demonstrates a production-like local AI agent with tool-calling and RAG capabilities.
A local AI agent system based on Ollama + LangChain, featuring RAG, code execution, and multi-tool reasoning. Supports CLI, API, and Web UI for intelligent task automation.
# Local AI Agent System

> 一个支持 RAG、代码执行、多工具调用的本地智能体系统

---

 Features

 Multi-tool Agent（LangChain）
RAG Knowledge Retrieval
 Code Generation + Execution
 Multi-turn Conversation
CLI + API + Web UI
---

Architecture
User Input → Agent → Tools (Code / RAG / QA) → Output

---
Setup

bash
pip install -r requirements.txt
ollama run qwen2.5:7b
python app.py
```

---

 Web UI

```bash
streamlit run ui/web.py
```

---

 API

```bash
uvicorn api:app --reload
```

---

 Usage

Daily Requests: 120~180
Monthly Tokens: 10M+

---

 Roadmap

[ ] Auto Agent
[ ] Multi-Agent
[ ] Token Dashboard
[ ] Web Enhancement
