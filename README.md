# SHL Conversational Assessment Recommender

## Project Overview

This project is a conversational assessment recommendation system built using FastAPI.

The system accepts multi-turn hiring conversations and recommends relevant SHL assessments based on:
- role type
- technologies
- hiring goals
- cognitive requirements
- behavioral requirements

The application supports conversational clarification, recommendation generation, unsupported technology handling, and refusal handling.

---

# Features

- FastAPI backend
- Conversational recommendation flow
- Stateless conversation handling
- Dynamic SHL assessment recommendations
- Clarification question handling
- Unsupported technology handling
- Legal/compliance refusal handling
- Multi-turn conversation support
- Swagger API testing
- Docker support
- Public conversation traces

---

# Architecture

```text
User Request
     ↓
FastAPI Endpoint (/chat)
     ↓
Conversation Processing
     ↓
Clarification / Recommendation Logic
     ↓
SHL Assessment Recommendation Response
```

---

# Project Structure

```text
project/
│
├── app/
│   ├── main.py
│   ├── routes/
│   ├── services/
│   ├── models/
│   └── data/
│
├── traces/
├── Dockerfile
├── requirements.txt
└── README.md
```

---

# API Endpoints

## GET /health

Returns API health status.

### Example Response

```json
{
  "status": "ok"
}
```

---

## POST /chat

Accepts full conversation history and returns:
- assistant reply
- assessment recommendations
- conversation status

### Example Request

```json
{
  "messages": [
    {
      "role": "user",
      "content": "Hiring senior Java backend engineers with SQL and AWS"
    }
  ]
}
```

### Example Response

```json
{
  "reply": "Based on your hiring requirements, here are recommended SHL assessments.",
  "recommendations": [
    {
      "name": "Core Java (Advanced Level) (New)",
      "url": "https://www.shl.com/products/product-catalog/view/core-java-advanced-level-new/",
      "reason": "Recommended for backend Java engineering roles.",
      "type": "Knowledge & Skills",
      "duration": "13 minutes"
    }
  ],
  "end_of_conversation": false
}
```

---

# Supported Recommendation Areas

The system currently supports:
- Java
- SQL
- AWS
- Python
- Docker
- Angular
- Spring
- Graduate hiring
- Cognitive testing
- Personality assessments
- Customer support hiring
- Sales hiring
- Finance hiring
- Safety hiring

---

# Clarification Flow

The system asks clarification questions when user requirements are incomplete.

### Example

User:
```text
Hiring Java developers
```

Assistant:
```text
What level are you hiring for — entry, mid, or senior?
```

This improves recommendation accuracy.

---

# Unsupported Technology Handling

The system avoids hallucinating unsupported assessments.

### Example

User:
```text
Hiring Rust developers
```

Assistant:
```text
SHL catalog currently does not contain a Rust-specific assessment.
```

---

# Refusal Handling

The system politely refuses legal or compliance advice requests.

### Example

User:
```text
Need legal compliance hiring advice
```

Assistant:
```text
I can help with assessment selection, but I cannot provide legal or regulatory advice.
```

---

# Public Conversation Traces

Sample public conversation traces are available in:

```text
traces/
```

These demonstrate:
- clarification flow
- recommendation logic
- graduate hiring
- cognitive assessments
- unsupported technologies
- refusal handling

---

# Installation

## Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Application

```bash
uvicorn app.main:app --reload
```

---

# Swagger API Testing

Open:

```text
http://127.0.0.1:8000/docs
```

---

# Docker Support

## Build Docker Image

```bash
docker build -t shl-agent .
```

## Run Docker Container

```bash
docker run -p 8000:8000 shl-agent
```

---

# Future Improvements

- OpenAI LLM integration
- Vector database retrieval
- Semantic search
- Dynamic SHL catalog ingestion
- Recommendation ranking
- Advanced conversational memory
- Better recommendation scoring

---

# Tech Stack

- Python
- FastAPI
- Uvicorn
- Docker

---

# Author

Aditya Tapase