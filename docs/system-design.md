# AI Banking Operations Copilot

## Project Overview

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

# Technology Stack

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
  - Local LLM runtime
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

---


# Natural Language → Banking Operation

The main purpose of the system is to convert natural-language requests into **controlled banking operations**.

### Example

```text
User

"Show my current balance."

        ↓

Natural Language Understanding

        ↓

Intent

GET_ACCOUNT_BALANCE

        ↓

Structured Command

{
  "intent": "GET_ACCOUNT_BALANCE",
  "accountNumber": "..."
}

        ↓

Validation

        ↓

Node.js Banking API

        ↓

Existing Banking Logic

        ↓

PostgreSQL

        ↓

Result

        ↓

AI Response

"Your current balance is ₹42,500."
```

The AI does not directly execute the operation.

It identifies **what the user wants**, while the existing banking backend remains responsible for **how the operation is executed**.

---

# High-Level System Design

```text
                  User
                   │
                   ▼
              Streamlit UI
                   │
                HTTP/REST
                   │
                   ▼
                FastAPI
                   │
            Python AI Layer
                   │
                   ▼
                 Ollama
                   │
            Structured Intent
                   │
                   ▼
               Pydantic
                   │
            Validated Command
                   │
              HTTP/REST
                   │
                   ▼
          Node.js Banking API
                   │
                   ▼
        Controller → Service
                   │
                   ▼
              Repository
                   │
                   ▼
                Prisma
                   │
                   ▼
             PostgreSQL
```

---

# What the AI Does NOT Handle

The AI is not responsible for:

```text
❌ Direct database access
❌ Prisma queries
❌ Banking business rules
❌ Balance calculations
❌ Authentication decisions
❌ Authorization decisions
❌ JWT generation
❌ Transaction execution
❌ Database writes
```

These remain responsibilities of the existing Node.js banking backend.

---

# Advantages of the Project

## 1. Natural-language banking interaction

Users can interact with banking capabilities conversationally instead of navigating multiple forms.

## 2. Reuses the existing banking backend

The AI layer does not require rewriting the existing Node.js banking application.

```text
Existing APIs
      ↑
      │
AI Copilot
```

## 3. Clear separation of responsibilities

```text
AI
↓
Understanding

Node.js
↓
Business execution

PostgreSQL
↓
System of record
```

## 4. Safer AI architecture

The LLM does not directly access the database or execute banking operations.

## 5. Controlled AI capabilities

Only explicitly supported operations can be executed.

This reduces the risk of hallucinated or unauthorized actions.

## 6. Reusable AI service

FastAPI provides a service boundary that can later be consumed by:

- Streamlit
- Angular
- Other applications
- Internal enterprise clients

## 7. Local AI capability

Ollama allows the project to use a local LLM, reducing dependency on a cloud-hosted LLM for the initial implementation.

## 8. Extensible architecture

The same foundation can later support:

```text
More Banking Tools
        ↓
Tool Calling
        ↓
Conversation Memory
        ↓
RAG
        ↓
Planner Agent
        ↓
MCP
```

## 9. Enterprise-style architecture

The project demonstrates multiple real-world engineering concepts:

```text
Microservice-style AI layer
REST APIs
JWT Authentication
RBAC
LLM Integration
Structured Outputs
Runtime Validation
Tool Orchestration
Backend Integration
Database Architecture
```

## 10. AI does not replace the banking system

The AI becomes an **intelligent interface and orchestration layer** over the existing banking platform while the existing backend remains authoritative.

---

> **The AI understands the user's intent, validates the proposed operation, and communicates with the existing banking APIs. The Node.js backend remains the trusted execution layer and PostgreSQL remains the source of truth.**
