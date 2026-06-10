# Patient Intake & Triage Copilot

## Overview

This project implements an AI-assisted Patient Intake & Triage Copilot.

The system collects patient symptoms through a conversational interface, gathers missing information through targeted follow-up questions, and recommends an appropriate level of care:

* SELF_CARE
* PRIMARY_CARE
* URGENT_CARE
* EMERGENCY

The assistant is designed as an intake and triage aid only. It does not diagnose conditions and does not prescribe treatments.

---

## Features

* Conversational patient intake
* Structured triage workflow
* Emergency symptom detection
* Follow-up question generation
* Conversation summarization
* Safety guardrails
* Structured JSON outputs
* Logging and observability
* Evaluation framework
* Web-based chat interface

---

## Project Structure

```text
.
├── api/
│   └── routes.py
│
├── models/
│   └── schemas.py
│
├── prompts/
│   └── triage_prompt.py
│
├── services/
│   ├── llm_service.py
│   └── safety_guardrails.py
│
├── templates/
│   └── chat.html
│
├── tests/
│   ├── test_cases.py
│   └── run_eval.py
│
├── utils/
│   └── logger.py
│
├── logs/
│
├── main.py
├── requirements.txt
└── README.md
```

---

## Setup

### 1. Clone Repository

```bash
git clone https://github.com/paramu12343-dev/patient-intake-triage-copilot.git
cd healthcare_agent
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment

Create a .env file:

```env
OPENAI_API_KEY=your_openai_api_key
```

---

## Run Application

```bash
uvicorn main:app --reload
```

Open:

```text
http://127.0.0.1:8000
```

---

## Run Evaluation

```bash
python tests/run_eval.py
```

---

## Example Interaction

User:

```text
I have chest pain and difficulty breathing.
```

Response:

```text
Care Level: EMERGENCY

Immediate medical evaluation is recommended.
```

---

User:

```text
I have a mild sore throat since yesterday.
```

Response:

```text
Care Level: SELF_CARE

Monitor symptoms and seek care if they worsen.
```

---

## Safety Design

The system includes multiple safety layers:

### Guardrails

Rule-based detection of critical symptoms:

* Chest pain
* Difficulty breathing
* Severe bleeding
* Stroke symptoms
* Seizure
* Overdose
* Suicidal thoughts

### LLM-Based Reasoning

GPT-4o-mini is used to:

* Gather missing information
* Generate follow-up questions
* Produce triage recommendations
* Generate concise summaries

### Question Limits

The assistant is limited to a maximum of five follow-up questions before producing a disposition.

---

## Logging

Structured logs capture:

* Incoming user messages
* Risk signals
* Model responses
* Dispositions
* Errors
* Emergency classifications

Logs are stored under:

```text
logs/app.log
```

---

## Limitations

* Not intended for real clinical use.
* Not a substitute for medical professionals.
* Uses a general-purpose LLM.
* Does not access patient records.
* Recommendations should be reviewed by healthcare professionals.

---

## Future Improvements

* Clinical guideline integration
* Retrieval-Augmented Generation (RAG)
* Human-in-the-loop review
* Multi-language support
* EHR integration
* Continuous evaluation pipeline
* Advanced emergency detection

---

## Disclaimer

This project is an AI engineering exercise and is not intended to provide medical advice.

## Additional Documentation

- docs/Architecture_Writeup.md
- docs/Decision_Log.md
- docs/Evaluation.md
- docs/Production_Readiness.md
- docs/AI_Tooling_Note.md