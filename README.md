# AI-Powered Pharmacovigilance Intelligence Assistant 💊🤖

An enterprise-ready AI system combining **NLP**, **Machine Learning**, **Retrieval-Augmented Generation (RAG)**, **FAISS Vector Search**, **LLMs**, and **LangGraph Multi-Agent Orchestration** to process adverse event reports, extract safety information, retrieve regulatory guidelines, and reduce hallucinations in Life Sciences / Drug Safety workflows.

---

## 🏛️ System Architecture

```text
               [ USER / SAFETY OFFICER ]
                          │
                          ▼
              [ STREAMLIT WEB INTERFACE ] (app.py)
                          │
                          ▼
                [ FASTAPI API BACKEND ] (main.py)
                          │
                          ▼
           [ LANGGRAPH AGENT ORCHESTRATOR ] (agent_orchestrator.py)
                          │
     ┌────────────────────┼────────────────────┐
     ▼                    ▼                    ▼
[SAFETY AGENT]     [DOCUMENT AGENT]     [GENERATION AGENT]
  - spaCy NER        - FAISS Vector      - Grounded AI
  - ML Classifier      Search              Synthesis
     │                    │                    │
     └────────────────────┼────────────────────┘
                          ▼
               [ VERIFICATION AGENT ] (verification_agent.py)
                 - Hallucination / Source Grounding Check
                          │
                          ▼
               [ SQLITE AUDIT LOG DB ] (database.py)
```

---

## 🌟 Core Features

- **Entity & Safety Information Extraction**: Automatically extracts Drug names, Adverse Events, Symptoms, and Severity using spaCy NLP.
- **Machine Learning Classification**: Categorizes reports into `Serious (High Priority)` vs `Non-Serious (Routine Monitoring)`.
- **RAG & Vector Search**: Retrieves top-k semantically relevant FDA/ICH regulatory documents from a FAISS vector index.
- **Multi-Agent Orchestration**: Powered by **LangGraph** to coordinate routing, extraction, retrieval, and synthesis across 4 specialized AI agents.
- **Hallucination Prevention & Source Verification**: A dedicated Verification Agent computes a Source Grounding Score (0-100%) to ensure responses stay strictly anchored in official guidance.
- **Compliance Audit Logging & Human-in-the-Loop Review**: All safety reports are saved into SQLite with a human review portal (`Approve` / `Flag for Review`).

---

## 🛠️ Technology Stack

- **Language & Frameworks**: Python 3.10+, FastAPI, Streamlit
- **Agentic AI & LLMs**: LangGraph, Sentence-Transformers (`all-MiniLM-L6-v2`)
- **Vector Database**: FAISS (Facebook AI Similarity Search)
- **NLP & Data Science**: spaCy (`en_core_web_sm`), Pandas, Scikit-learn
- **Storage**: SQLite3

---

## 🚀 Quick Start (Local Setup)

### 1. Clone & Install Dependencies
```bash
cd ~/Desktop/PharmacovigilanceAssistant
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

### 2. Start the Backend API
```bash
uvicorn main:app --reload
```
*API Swagger Documentation will be available at:* `http://127.0.0.1:8000/docs`

### 3. Start the Streamlit Web Interface
In a separate terminal tab:
```bash
streamlit run app.py
```
*Web App will open at:* `http://localhost:8501`

---

## 🎤 Interview Pitch (Targeting Life Sciences & ArisGlobal)

> *"I developed an end-to-end AI-powered Pharmacovigilance Intelligence Assistant to solve a major bottleneck in Life Sciences: processing large volumes of safety narratives while maintaining strict regulatory compliance and auditability. The system uses spaCy NLP and Scikit-Learn for entity extraction and classification, a FAISS vector database for RAG retrieval over FDA guidelines, and a 4-agent LangGraph workflow. To prevent AI hallucinations in drug safety, I added a Verification Agent that calculates a Source Grounding Confidence Score and logs all reports into an audit trail database for human safety officer sign-off."*
