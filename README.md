# 🚀 AI Agent System — Web Search + RAG
> A production-oriented AI system combining retrieval, reasoning, and tool-based intelligence for real-world applications.


## 🧠 Overview

This project designs and implements a **modular AI agent system** that combines:

* 🔎 **Tool-using Web Search Agent**
* 📄 **Document Question Answering using Retrieval-Augmented Generation (RAG)**
* 🧠 **LLM-powered summarization and reasoning**

The system is designed to simulate **real-world AI workflows**, integrating:

* Large Language Models (LLMs)
* Vector databases (FAISS)
* External data retrieval (web search)

> This is not a demo script — it is a **structured AI system with modular components, extensibility, and production-oriented design choices**.

---

## 🎯 Problem Statement

Modern AI applications require combining LLMs with external tools and structured retrieval to produce reliable, context-aware responses.

This project addresses:
- Hallucination in LLM responses
- Lack of real-time data access
- Inefficient document understanding

by integrating retrieval pipelines and tool-based reasoning into a unified system.

---

## ✨ Key Features

* 🔎 **Web Search Agent**

  * Uses DuckDuckGo (no paid API dependency)
  * Generates answers grounded in real web data
  * Returns **clean, decoded source links**

* 📄 **PDF RAG Agent**

  * Extracts and processes document text
  * Chunking + embedding pipeline
  * FAISS-based semantic retrieval
  * Context-aware question answering

* 🧠 **Summarization Engine**

  * Chunk-wise summarization to avoid token overflow
  * Combines summaries into coherent output

* ⚙️ **Modular Architecture**

  * Separate components for LLM, retrieval, embeddings, agents
  * Easily extendable to new tools or models

* 🪵 **Structured Logging**

  * Replaces print debugging
  * Tracks system flow and API calls

* 🔐 **Config-driven design**

  * Environment-based API keys & model selection

---

## 🏗️ System Architecture

### 🔎 Web Search Agent

```
User Query
   ↓
DuckDuckGo Search (HTML scraping)
   ↓
Extract Titles + Links
   ↓
LLM (Answer Generation)
   ↓
Final Answer + Sources
```

---

### 📄 PDF RAG Pipeline

```
PDF → Text Extraction
      ↓
Chunking (with overlap)
      ↓
Embeddings (Sentence Transformers)
      ↓
FAISS Vector Store
      ↓
Similarity Retrieval
      ↓
LLM (Context-based Answer)
```

---

## 🧩 Project Structure

```
slooze-ai-agent/
│
├── agent/
│   ├── llm.py                # LLM abstraction layer
│   ├── pdf_agent.py         # RAG pipeline
│   ├── web_search_agent.py  # Web search agent
│   ├── retriever.py         # FAISS vector store
│   ├── embeddings.py        # Embedding model
│   ├── utils.py             # Text cleaning + chunking
│   ├── logger.py            # Structured logging
│   └── __init__.py
│
├── data/                    # Input PDFs
├── vector_store/            # FAISS index storage
├── app.py                   # CLI entry point
├── requirements.txt
└── README.md
```

---

## ⚙️ Tech Stack

* **Python**
* **Groq API** (LLM inference)
* **Sentence Transformers** (Embeddings)
* **FAISS** (Vector similarity search)
* **BeautifulSoup** (Web scraping)
* **PyPDF** (Document processing)

---

## 🛠️ Setup Instructions

```bash
git clone <your-repo-link>
cd slooze-ai-agent

python -m venv venv
venv\Scripts\activate   # Windows

pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file:

```
GROQ_API_KEY=your_api_key
MODEL_NAME=llama-3.1-8b-instant
```

---

## ⚡ Quick Start

```bash
pip install -r requirements.txt
python app.py
```

---

## 🧪 Example Usage

```
1 → LLM Demo  
2 → PDF RAG Agent  
3 → Web Search Agent
```

---

## 🖥️ Sample Output

### 📸 CLI Output

Below is a sample execution of the system demonstrating:

* Web search query processing
* LLM-based answer generation
* Source attribution from real-time web data

![Sample Output](assets/sample-output-1.png)
![Sample Output](assets/sample-output-2.png)
![Sample Output](assets/sample-output-2.1.png)
![Sample Output](assets/sample-output-3.png)

---

## 🧠 Design Decisions

* **FAISS for vector search**

  * Chosen for fast, local, low-latency retrieval

* **Chunking strategy**

  * Improves semantic retrieval and avoids context loss

* **LLM abstraction layer**

  * Enables easy switching between providers (Groq/OpenAI/Ollama)

* **DuckDuckGo scraping**

  * Avoids reliance on paid APIs while maintaining functionality

* **Chunk-wise summarization**

  * Prevents token overflow and improves reliability

* **Structured logging**

  * Improves debugging and observability

---

## ⚖️ Trade-offs

* Free web scraping vs reliability of paid APIs
* Simplicity vs optimal chunking strategies
* Local vector store vs scalable cloud-based solutions
* Token limits vs summarization depth

---

## 🚀 Future Improvements

* Streamlit / web UI interface
* Multi-document support
* Advanced retrieval ranking (re-ranking models)
* API deployment (FastAPI)
* Caching layer for repeated queries
* Integration with external search APIs (Tavily / SerpAPI)

---

## 📌 Key Takeaways

This project demonstrates:

* Building **AI agents with tool usage**
* Implementing **RAG pipelines from scratch**
* Designing **modular, production-oriented systems**
* Handling **real-world constraints (tokens, APIs, data)**

---

## 📊 System Capabilities

- Answers real-world queries using live web data with source attribution
- Performs document-grounded Q&A with semantic retrieval
- Generates structured summaries from long documents without token overflow
- Handles edge cases like missing context and API limits

---

## ⚡ Engineering Highlights

- Designed modular agent architecture for scalability and maintainability
- Implemented chunk-based summarization to overcome LLM token limits
- Added structured logging for observability and debugging
- Built retrieval pipeline using FAISS for efficient similarity search
- Cleaned and normalized external web data for reliable output

---

## 🙌 Conclusion

This system reflects a practical approach to modern AI engineering by combining:

* Retrieval
* Reasoning
* External tools

into a unified, extensible architecture.
This project reflects an engineering-first approach to building reliable, scalable AI systems beyond simple model usage.
---

## 📬 Contact

**Sowjanya R**
📧 [sowjanyaravindra438@gmail.com](mailto:sowjanyaravindra438@gmail.com)
🔗 LinkedIn: https://www.linkedin.com/in/r-sowjanya-ba97142a3/

---
