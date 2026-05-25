# How to Run

### Prerequisites

Make sure you have the following installed:

- Python 3.12+
- Node.js
- `pnpm`
- `uv`

---

### Environment Setup

Create a `.env.local` file in both:

- `agent/`
- `frontend_voice/`

Use the provided `.env.example` files as reference.

---

### Start the Project

Open **3 separate terminals**.

---

### 1. Run the Agent

```bash
cd agent

uv sync

uv run src/agent.py dev
```

---

### 2. Run the FastAPI Webhook

```bash
cd webhook

uv sync

uvicorn main:app --reload
```

---

### 3. Run the Frontend

```bash
cd frontend_voice

pnpm install

pnpm run dev
```

# Architecture

## Stack
- **Backend:** FastAPI + LiveKit Agents
- **Frontend:** React

## Voice Pipeline
- **STT:** AssemblyAI Universal-3 Pro Streaming (`assemblyai/u3-rt-pro`)
- **LLM:** OpenAI GPT-4o-mini
- **TTS:** Cartesia Sonic-3 (`sameer`, en-IN)

## LiveKit
- Runs locally using LiveKit cloud/server infrastructure for real-time media handling.
- Deployment was intentionally skipped to prioritize conversational quality and reliability.

## Why These Choices
- `gpt-4o-mini` balanced latency, reasoning, and cost effectively.
- Multiple STT/TTS providers were evaluated for:
  - recognition accuracy
  - latency
  - conversational naturalness
  - Indian English support
- Cartesia Sonic-3 produced the most natural conversational output.
- AssemblyAI streaming STT provided the best real-time stability.

---

# Voice Pipeline

## Overview
Built a real-time voice-to-voice conversational agent using LiveKit Agents with support for:
- continuous streaming conversations
- interruption handling
- conversational turn-taking
- discovery-call style interaction

## Features
- Low-latency STT → LLM → TTS pipeline
- Prompt guardrails for safer responses
- Confirmation flow for sensitive information:
  - full name
  - email address
- Structured information extraction via internal tool calls

## Tradeoffs
- Prioritized reliability and conversational flow over advanced UI synchronization.
- Kept architecture intentionally simple for stable local execution within the assignment timeline.

---

# Discovery Flow

## Design
The agent behaves like a founder conducting a discovery call rather than a form-filling bot.

## Information Captured
- Full name
- Email
- Company name
- Designation
- Industry type
- Problem statement
- Requested features/work
- Additional business context

## Decisions
- Sensitive data is confirmed before persistence.
- Discovery data is stored incrementally through internal tool calls instead of relying on final transcript parsing.

---

# Data Persistence

After the call ends and required fields are collected, data is sent to a webhook endpoint.

## Current Setup
- FastAPI webhook endpoint

## Extensible Integrations
- Google Sheets
- Slack
- CRM systems
- Email alerts
- Databases

---

# Q&A System

## Knowledge Base
Company website information is converted into structured JSON/tool-call retrieval.

Instead of injecting large prompts every turn, the LLM selectively fetches information through tools.

## Example Tool Calls
- `get_previous_work`
- company/service retrieval
- pricing/process lookup

## Benefits
- lower token usage
- cleaner prompts
- better scalability
- easier maintainability
- reduced hallucinations

---

# Prompting & Guardrails

## Current Measures
- Strict system prompts
- Confirmation-based storage flow
- Basic conversational guardrails
- Fallback prompts if markdown prompt files fail

## Prompt Architecture
Prompts are stored in Markdown files for easier iteration and updates.

Default prompts act as fallback protection.

## Planned Improvements
- Dedicated guardrail model using Groq + `gpt-oss-safeguard`
- Independent validation for:
  - prompt injection detection
  - jailbreak prevention
  - malicious instruction filtering
- Separation of safety from the primary conversational LLM

---

# Frontend

## Current State
React frontend focused on functional real-time voice interaction.

## Planned Features
- Live discovery field updates
- Service cards during company Q&A
- Process visualization
- Speaking/listening indicators
- Persistent transcript panel
- Editable final message for correcting STT mistakes

---

# Known Limitations
- Not publicly deployed
- Synchronized visual layer incomplete
- Limited frontend polish
- Safety validation relies mostly on prompting
- No dedicated authentication or session persistence yet

---

# Future Improvements
- Dedicated guardrail/safety layer
- Fully synchronized React visual system
- Editable transcript correction flow for latest user message
- Production deployment and scaling
- Advanced conversation memory and summarization
- Multi-agent workflows (discovery → scheduling handoff)
