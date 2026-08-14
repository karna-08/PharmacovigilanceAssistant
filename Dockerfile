# Multi-stage Dockerfile for FastAPI + Streamlit Pharmacovigilance System
FROM python:3.10-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy project requirements
COPY requirements.txt .

# Install Python packages
RUN pip install --no-cache-dir -r requirements.txt
RUN python -m spacy download en_core_web_sm

# Copy application source code
COPY . .

# Expose ports for FastAPI (8000) and Streamlit (8501)
EXPOSE 8000
EXPOSE 8501

# Command to start backend and frontend concurrently
CMD python3 -m uvicorn main:app --host 0.0.0.0 --port 8000 & python3 -m streamlit run app.py --server.port 8501 --server.address 0.0.0.0
