# Architecture Writeup

## Overview

The Patient Intake & Triage Copilot is an AI-assisted healthcare intake system that gathers patient-reported symptoms, asks targeted follow-up questions, and recommends an appropriate level of care.

The system is designed to assist with intake and triage rather than diagnosis. It combines deterministic safety guardrails with LLM-based reasoning to reduce the risk of unsafe recommendations.

The four supported care levels are:

* SELF_CARE
* PRIMARY_CARE
* URGENT_CARE
* EMERGENCY

---

# System Architecture

```text
+----------------------+
|      User UI         |
|   (Chat Interface)   |
+----------+-----------+
           |
           v
+----------------------+
|      FastAPI API     |
+----------+-----------+
           |
           v
+----------------------+
| Safety Guardrails    |
| (High-Risk Checks)   |
+----------+-----------+
           |
           v
+----------------------+
| GPT-4o-mini          |
| Triage Reasoning     |
+----------+-----------+
           |
           v
+----------------------+
| Triage Response      |
| + Care Recommendation|
+----------+-----------+
           |
           v
+----------------------+
| Logging & Audit      |
+----------------------+
```

---

# Request Flow

### Step 1: User Input

The user enters symptoms through the chat interface.

Example:

> "I have had a fever for two days."

The frontend sends:

```json
{
  "message": "...",
  "summary": "...",
  "question_count": 1
}
```

to the FastAPI backend.

---

### Step 2: Safety Guardrails

Before invoking the LLM, the request is passed through deterministic safety checks.

Examples of high-risk symptoms:

* Chest pain
* Difficulty breathing
* Severe bleeding
* Stroke-like symptoms
* Seizure
* Overdose
* Suicidal intent

This layer provides an interpretable safety mechanism and reduces reliance on model reasoning alone.

---

### Step 3: LLM-Based Triage

GPT-4o-mini is used for:

* Information gathering
* Follow-up question generation
* Symptom summarization
* Care-level recommendation

The model is instructed to:

* Never diagnose
* Never prescribe medication
* Ask only targeted questions
* Stop after a maximum of five follow-up questions
* Return structured JSON responses

---

### Step 4: Response Generation

The model returns either:

#### Follow-Up Question

```json
{
  "status": "QUESTION",
  "reply": "How high is your temperature?"
}
```

#### Final Recommendation

```json
{
  "status": "FINAL",
  "care_level": "SELF_CARE",
  "reply": "..."
}
```

The frontend converts the structured response into a user-friendly chat message.

---

### Step 5: Logging

Structured logs capture:

* Incoming messages
* Question counts
* Risk detections
* Model outputs
* Final dispositions
* Errors and exceptions

These logs support observability and debugging.

---

# Conversation Memory Strategy

Instead of sending the entire chat history to the LLM, the system maintains a running summary.

Advantages:

* Lower token usage
* Reduced latency
* Lower cost
* Simpler state management

The summary contains:

* Symptoms
* Duration
* Severity
* Important negatives
* Previous answers

---

# Safety Design

Healthcare triage is a high-risk domain.

To improve safety, the design uses two layers:

### Layer 1: Deterministic Guardrails

Rule-based detection of obvious emergencies.

Advantages:

* Explainable
* Fast
* Predictable

### Layer 2: LLM Reasoning

Used for:

* Ambiguous symptoms
* Follow-up questioning
* Context synthesis

Advantages:

* Flexible
* Natural conversation
* Handles incomplete information

This hybrid design avoids relying entirely on the LLM.

---

# Model Selection

GPT-4o-mini was selected because it offers:

* Low latency
* Low cost
* Good instruction following
* Strong JSON output reliability

Larger models may provide improved reasoning but at increased cost and response time.

---

# Key Trade-Offs

### Conversation Summary vs Full History

Chosen: Summary

Pros:

* Lower cost
* Lower latency
* Simpler implementation

Cons:

* Some historical detail may be lost

---

### GPT-4o-mini vs Larger Models

Chosen: GPT-4o-mini

Pros:

* Fast responses
* Lower operational cost

Cons:

* Potentially weaker reasoning than frontier models

---

### Rule-Based Safety + LLM vs LLM Only

Chosen: Hybrid

Pros:

* Better safety
* More interpretable decisions
* Reduced risk of missed emergencies

Cons:

* Additional engineering complexity

---

# Conclusion

The final architecture prioritizes safety, simplicity, observability, and cost-efficiency. The system combines deterministic safety checks with LLM-based reasoning to create a practical triage workflow while avoiding direct diagnosis or treatment recommendations.
