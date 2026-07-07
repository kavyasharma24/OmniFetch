# 🔍 OmniFetch - Multi-Agent Research System

An AI-powered **Multi-Agent Research Assistant** that automates the complete research workflow using multiple specialized AI agents. The system searches the web, extracts relevant information, generates a structured research report, and evaluates its own output for quality.

---

## ✨ Features

- 🔎 AI-powered web search using Tavily
- 📖 Automatic webpage scraping with BeautifulSoup
- 🤖 Multi-Agent workflow using LangGraph & LangChain
- ✍️ Generates structured research reports
- 🧐 Critic agent reviews and scores the report
- 🔄 Supports both **Groq** and **Google Gemini**
- 🌐 Interactive Streamlit interface

---

## 🚀 Live Demo

🔗 https://omnifetchgit-buhnappppuimugsk2twmmawl.streamlit.app/

---

## 🏗️ Architecture

```
User Query
     │
     ▼
 Search Agent
     │
     ▼
 Reader Agent
     │
     ▼
 Writer Agent
     │
     ▼
 Critic Agent
     │
     ▼
 Final Research Report
```

---

## 🛠️ Tech Stack

| Category | Technologies |
|----------|--------------|
| Language | Python 3.13 |
| Framework | LangChain, LangGraph |
| LLMs | Groq, Google Gemini |
| Search | Tavily API |
| Web Scraping | BeautifulSoup4, Requests |
| UI | Streamlit |
| Environment | uv, python-dotenv |

---

## 📂 Project Structure

```
OmniFetch/
│── agents.py
│── app.py
│── pipeline.py
│── tools.py
│── requirements.txt
│── .gitignore
```

---

## ⚙️ Installation

```bash
git clone https://github.com/kavyasharma24/OmniFetch.git

cd OmniFetch

uv sync
```

Create a `.env` file:

```env
LLM_PROVIDER=groq

GROQ_API_KEY=your_key
GEMINI_API_KEY=your_key
TAVILY_API_KEY=your_key
```

---

## ▶️ Run

### Terminal

```bash
uv run pipeline.py
```

### Streamlit UI

```bash
streamlit run app.py
```

---

## 📌 Example Workflow

```
Research Topic
      │
      ▼
Search Agent
      │
      ▼
Reader Agent
      │
      ▼
Writer Agent
      │
      ▼
Critic Agent
      │
      ▼
Final Report
```

---

## 🚀 Future Improvements

- Multi-source scraping
- PDF & document support
- Citation generation
- Report export (PDF/DOCX)
- Memory-enabled research sessions

---

## 👩‍💻 Author

**Kavya Sharma**

If you found this project useful, feel free to ⭐ the repository.
