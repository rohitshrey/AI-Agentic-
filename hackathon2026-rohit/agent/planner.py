from utils.llm import call_llm
import json
import re

def create_plan(ticket):
    prompt = f"""
    You are an AI support agent.

    Ticket: {ticket}

    Available tools:
    get_order, get_customer, search_knowledge_base, check_refund_eligibility

    Create a plan (list of tools to call).

    Return ONLY JSON:
    {{
      "plan": ["tool1", "tool2", "tool3"]
    }}
    """

    response = call_llm(prompt)

    try:
        json_match = re.search(r'\{.*\}', response, re.DOTALL)
        if json_match:
            data = json.loads(json_match.group(0))
            return data["plan"]
    except:
        pass # print("⚠️ Planner fallback used")

    # fallback
    return ["search_knowledge_base"]