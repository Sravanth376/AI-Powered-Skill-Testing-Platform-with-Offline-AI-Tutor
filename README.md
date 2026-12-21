# 🎓 Skill Testing Platform with AI Tutor

> 🧠 Adaptive skill assessment platform featuring **FastAPI**, **PostgreSQL** (with local SQLite fallback), and an offline **Gemma 4 AI Tutor** via Ollama. 100% local AI, zero API keys required.

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-009688?style=for-the-badge&logo=fastapi)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-14+-336791?style=for-the-badge&logo=postgresql)
![SQLite](https://img.shields.io/badge/SQLite-3-003B57?style=for-the-badge&logo=sqlite)
![Gemma 4](https://img.shields.io/badge/AI-Gemma%204%20(Ollama)-8A2BE2?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

---

## ✨ Features

| Feature | Description |
|---|---|
| 🤖 **Gemma 4 AI Coding Tutor** | Streaming 100% local AI coding tutor powered by **Gemma 4 (`gemma4:e4b`)** via Ollama. |
| ⚡ **FastAPI Backend** | High-performance async Python backend server with Starlette session security. |
| 🗄️ **Dual Database Engine** | Native **PostgreSQL** database support with automatic, zero-config **SQLite** (`db/platform.db`) fallback. |
| 🎯 **Full-Screen Adaptive Exams** | Responsive, 100vh viewport-fitted 5-stage difficulty progression (`Easy` ➔ `Experienced`). |
| 📊 **Neural Analytics** | Real-time skill radar charts, topic breakdowns, and GenAI study recommendations. |
| 🏆 **Leaderboard & Ranks** | Global student rankings, accuracy scores, and percentile metrics. |

---

## 🤖 AI Architecture & Local RAG

The platform integrates a hybrid **Retrieval-Augmented Generation (RAG)** pipeline:

```
[ User Query ]
      │
      ▼
┌───────────────────────────────────────┐
│ Vector Search (FAISS + MiniLM Embeds) │
└───────────────────────────────────────┘
      │
      ▼
┌───────────────────────────────────────┐
│ Ollama Local LLM (gemma4:e4b)         │ ◄── 100% Offline & Private
└───────────────────────────────────────┘
      │
      ▼ (NDJSON Token Stream)
[ Live Chat UI ]
```

- **RAG Pre-Indexing**: Queries FAISS knowledge base (`sentence-transformers/all-MiniLM-L6-v2`) for instant factual lookup.
- **Local Gemma 4 Engine**: Generates code explanations and solution walkthroughs without sending data to external APIs.

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **Backend Framework** | FastAPI, Starlette SessionMiddleware, Uvicorn |
| **Database** | PostgreSQL (`psycopg2`), SQLite (`db/platform.db` fallback) |
| **AI / LLM Engine** | Gemma 4 (`gemma4:e4b`) via `ollama` SDK |
| **Vector Engine** | FAISS CPU + `sentence-transformers` (`all-MiniLM-L6-v2`) |
| **Frontend UI** | HTML5, JavaScript (ES6+), Tailwind CSS (Dark Glassmorphic System) |
| **Question Datasets** | Python (500+ MCQs) & C (150+ MCQs) with CSV parsing |

---

## 🚀 Quick Start

### 1. Prerequisites
- Python 3.10+
- [Ollama installed](https://ollama.com) with Gemma 4 model pulled:
  ```bash
  ollama pull gemma4:e4b
  ```

### 2. Installation

```bash
# Clone repository
git clone https://github.com/RohitSrivatsa29/-SKILL-TESTING-PLATFORM-WITH-AI-TUTOR.git
cd -SKILL-TESTING-PLATFORM-WITH-AI-TUTOR

# Install Python dependencies
pip install -r requirements.txt

# Setup Environment File
cp .env.example .env
```

### 3. Run Application

```bash
# Launch FastAPI server with Uvicorn
python -m uvicorn app:app --host 127.0.0.1 --port 5000 --reload
```

Open your browser at **[http://127.0.0.1:5000](http://127.0.0.1:5000)**!

---

## 📁 Project Structure

```
├── app.py                      # FastAPI routes & application configuration
├── models_standalone.py        # PostgreSQL DDL & SQLite fallback database layer
├── adaptive_exam_dual.py       # Dynamic question loader & adaptive exam logic
├── chatbot_engine.py           # Gemma 4 LLM & RAG query streaming handler
├── chatbot_knowledge_base.py   # RAG vector index manager
├── summary_generator.py        # Analytics performance summary generator
├── study_plan_ai.py            # AI study plan generation module
├── db/
│   ├── postgres_schema.sql     # PostgreSQL database DDL schema
│   └── platform.db             # SQLite local database fallback
├── data/
│   ├── python_mcq_dataset.csv  # 500+ Python assessment questions
│   └── c_mcq_dataset.csv       # 150+ C assessment questions
├── static/
│   └── images/                 # Graphic visual assets
└── templates/                  # Dark mode glassmorphism HTML templates
```

---

## 📜 License

Distributed under the MIT License. See `LICENSE` for more information.
