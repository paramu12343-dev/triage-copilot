# Decision Log

This document records key product and technical decisions made during implementation, including assumptions made where the assignment specification was intentionally open-ended.

---

# Decision 1: Use GPT-4o-mini as the Primary Model

## Decision

Use GPT-4o-mini for triage reasoning and follow-up question generation.

## Rationale

The assignment allows flexibility in model selection.

GPT-4o-mini provides:

* Good reasoning quality
* Reliable structured JSON outputs
* Low latency
* Lower cost compared to larger frontier models

## Alternatives Considered

* GPT-4.1
* GPT-4o
* Local LLMs (Llama, Mistral)

## Why Not Chosen

Larger models increase cost and latency.

Local models would improve privacy but require additional infrastructure and may reduce reasoning quality.

---

# Decision 2: Use Summary-Based Memory Instead of Full Chat History

## Decision

Maintain a running conversation summary rather than sending the entire chat history.

## Rationale

Benefits:

* Lower token usage
* Reduced latency
* Lower cost
* Simpler state management

## Trade-Off

Some conversational detail may be lost.

Given the short intake workflow, this was considered acceptable.

---

# Decision 3: Use Deterministic Safety Guardrails Alongside the LLM

## Decision

Implement a separate safety layer before model reasoning.

## Rationale

The assignment explicitly discourages relying entirely on the LLM for emergency detection.

Examples handled through guardrails:

* Chest pain
* Difficulty breathing
* Severe bleeding
* Stroke-like symptoms
* Overdose
* Suicidal intent

## Benefit

Provides an interpretable and auditable safety mechanism.

---

# Decision 4: Limit Follow-Up Questions

## Decision

Maximum of five follow-up questions.

## Rationale

Without limits, LLMs can enter long or repetitive questioning loops.

A hard limit ensures:

* Better user experience
* Predictable behavior
* Lower token consumption

---

# Decision 5: Separate Prompt Management

## Decision

Store prompts in a dedicated prompts module.

## Rationale

Prompts become first-class assets and can evolve independently from application logic.

Benefits:

* Better maintainability
* Easier experimentation
* Cleaner service code

---

# Decision 6: Use Structured JSON Responses

## Decision

Require the LLM to return structured JSON.

## Rationale

Benefits:

* Easier parsing
* Reliable UI rendering
* Simplified logging
* Easier evaluation

Alternative free-form text responses were rejected because they are harder to validate programmatically.

---

# Decision 7: FastAPI for Backend Implementation

## Decision

Use FastAPI as the application framework.

## Rationale

Benefits:

* Lightweight
* Fast development
* Strong typing support
* Automatic request validation
* Simple deployment

---

# Decision 8: Simple Web Chat Interface

## Decision

Implement a lightweight HTML/JavaScript chat interface.

## Rationale

The goal of the assignment is evaluation of the AI workflow rather than frontend complexity.

A simple interface was sufficient to demonstrate:

* User interaction
* Multi-turn conversations
* Triage recommendations

---

# Decision 9: Logging and Observability

## Decision

Implement structured logging for all critical system events.

## Logged Events

* User messages
* Risk signals
* LLM outputs
* Care-level decisions
* Exceptions

## Rationale

The assignment specifically requests observability and inspectable behavior.

---

# Deliberately Left Out

The following features were intentionally excluded due to scope constraints:

### Electronic Health Record (EHR) Integration

Not required for demonstrating triage workflow design.

---

### Retrieval-Augmented Generation (RAG)

No external clinical knowledge base was required for the assignment.

---

### Multi-Agent Orchestration

LangGraph and agent-based orchestration were considered but not implemented because the workflow is linear and does not require complex state transitions.

---

### Fine-Tuned Medical Models

The assignment emphasized design decisions and evaluation rather than model training.

---

### Production Authentication and User Accounts

User management was outside the scope of the assignment.

---

# Summary

The implementation prioritizes:

* Safety
* Simplicity
* Observability
* Cost efficiency
* Clear evaluation

while intentionally avoiding unnecessary complexity that would not materially improve the triage workflow.
