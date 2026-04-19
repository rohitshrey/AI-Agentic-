from utils.llm import call_llm
import json
import re

def decide_action(ticket, results):
    prompt = f"""
    You are an AI support agent.

    Ticket: {ticket}
    Tool Results: {results}

    Decide best action:
    - issue_refund
    - send_reply
    - escalate

    RULES:
    - Refund ONLY if eligible
    - If delivery delayed → send_reply
    - If unsure → escalate

    Return ONLY JSON:
    {{
      "action": "...",
      "confidence": 0.0
    }}
    """

    response = call_llm(prompt)

    # =========================
    # 🔥 SAFE JSON PARSING
    # =========================
    try:
        match = re.search(r'\{.*\}', response, re.DOTALL)
        if match:
            decision = json.loads(match.group(0))
        else:
            raise Exception("No JSON found")
    except:
        # print("⚠️ Decision fallback used")
        decision = {"action": "escalate", "confidence": 0.3}

    # =========================
    # 🔥 CONFIDENCE FIX
    # =========================
    if "confidence" not in decision:
        decision["confidence"] = 0.7

    if decision["confidence"] == 0:
        decision["confidence"] = 0.6

    if decision["confidence"] > 1:
        decision["confidence"] = 0.9

    # =========================
    # 🔥 TOOL-DRIVEN DECISION (PRIORITY)
    # =========================

    # 1️⃣ Refund logic (highest priority)
    if "check_refund_eligibility" in results:
        if results["check_refund_eligibility"].get("eligible"):
            return {
                "action": "issue_refund",
                "confidence": 0.85
            }
        else:
            return {
                "action": "send_reply",
                "confidence": 0.7
            }

    # 2️⃣ Delivery issue logic
    if "get_order" in results:
        status = results["get_order"].get("status")

        if status == "delayed":
            return {
                "action": "send_reply",
                "confidence": 0.75
            }

        if status == "lost":
            return {
                "action": "issue_refund",
                "confidence": 0.8
            }

    # 3️⃣ Tool failure → escalate
    if "failed" in results.values():
        return {
            "action": "escalate",
            "confidence": 0.5
        }

    # =========================
    # 🔥 FINAL FALLBACK
    # =========================
    if decision["action"] not in ["issue_refund", "send_reply", "escalate"]:
        decision["action"] = "escalate"
        decision["confidence"] = 0.5

    return decision