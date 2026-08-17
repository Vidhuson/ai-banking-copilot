# AI Banking Operations Copilot

## 1. Project Overview

The **AI Banking Operations Copilot** is an AI-powered conversational layer built on top of the existing Digital Banking backend.

The goal is to allow users to interact with banking operations using **natural language instead of navigating multiple forms or screens**.

For example:

```text
User:
"What's my current account balance?"
```

The AI understands the request, identifies the required banking operation, validates the structured command, and calls the existing Node.js banking API.

The AI layer does **not** directly access the database or implement banking business rules.

---

# 2. Technology Stack

## Frontend / AI UI

- **Streamlit**
  - Conversational AI interface
  - Displays AI responses
  - Displays operation details
  - Provides confirmation for write operations

## AI Service

- **Python**
  - AI orchestration
  - Intent detection
  - Structured command processing
  - Backend API integration

- **FastAPI**
  - Exposes the Python AI service as an HTTP API
  - Receives requests from Streamlit
  - Returns AI responses

- **Ollama**
  - Local LLM runtime - Qwen Model
  - Performs natural-language understanding
  - Converts user requests into structured intents

- **Pydantic**
  - Validates structured AI output
  - Ensures only supported commands and valid fields are processed

## Existing Banking Backend

- **Node.js**
- **Express.js**
- **JWT Authentication**
- **RBAC Authorization**
- **Controller → Service → Repository architecture**
- **Prisma ORM**

## Database

- **PostgreSQL**

