# starter file
# 🤖 Autonomous Support Agent

## 🚀 Overview

This project is an AI-powered autonomous support agent that processes customer tickets, calls relevant tools, and makes intelligent decisions such as issuing refunds, replying, or escalating issues.

Unlike traditional chatbots, this system performs **multi-step reasoning and action execution**, making it closer to real-world production systems.

---

## 🔥 Key Features

* 🧠 LLM-based reasoning (Groq LLaMA 3.1)
* 🔧 Tool integration (order, customer, refund eligibility)
* ⚙️ Autonomous decision-making
* 🛡️ Guardrails for safe and reliable decisions
* 📊 Confidence scoring
* 📄 Full audit logging (explainability)
* ⚡ Async processing for scalability
* 💻 Interactive CLI interface

---

## 🏗️ Architecture

```
User Ticket
    ↓
Planner (LLM)
    ↓
Tool Execution
    ↓
Decision Engine (LLM + Rules)
    ↓
Final Action (Refund / Reply / Escalate)
    ↓
Audit Log
```

---

## 🧠 How It Works

1. **Planner**

   * Uses LLM to generate a sequence of tools required to solve the ticket.

2. **Executor**

   * Executes the planned tools (mock APIs like order lookup, eligibility check).

3. **Decision Engine**

   * Combines LLM reasoning with rule-based guardrails to make final decisions.

4. **Memory**

   * Stores past customer interactions (for context awareness).

5. **Logger**

   * Saves full reasoning pipeline (plan → execution → decision) for transparency.

---

## 🖥️ Demo (CLI)

Run the CLI:

```bash
python cli.py
```

Example Output:

```
📩 Ticket: refund
🧠 Reasoning: get_order → check_refund_eligibility
⚙️ Decision: issue_refund
📊 Confidence: 0.85
```

---

## 📂 Project Structure

```
agent/
  planner.py
  executor.py
  decision_engine.py
  orchestrator.py
  memory.py

tools/
  (mock APIs)

utils/
  llm.py
  logger.py

data/
  tickets.json

outputs/
  audit_log.json

cli.py
main.py
README.md
```

---

## 🔐 API Setup

1. Get a free API key from Groq
2. Add your key in `utils/llm.py`:

```python
client = Groq(api_key="YOUR_API_KEY")
```

---

## 💡 Why This Is Not a Chatbot

| Feature              | Chatbot | This Agent |
| -------------------- | ------- | ---------- |
| Tool usage           | ❌       | ✅          |
| Multi-step reasoning | ❌       | ✅          |
| Action execution     | ❌       | ✅          |
| Decision making      | ❌       | ✅          |
| Logging              | ❌       | ✅          |

> Chatbots respond. Agents resolve.

---

## 🚀 Future Improvements

* 🌐 Web UI (Streamlit)
* 🔗 Real API integrations
* 🧠 Vector database memory
* 🤝 Multi-agent coordination

---

## 👨‍💻 Author

Rohit Kumar
