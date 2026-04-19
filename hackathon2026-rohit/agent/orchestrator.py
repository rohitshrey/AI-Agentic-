from agent.planner import create_plan
from agent.executor import execute_plan
from agent.decision_engine import decide_action
from agent.memory import update_memory, get_customer_history
from utils.logger import log_step

async def process_ticket(ticket):
    ticket_id = ticket.get("id", "unknown")
    customer_id = ticket.get("customer_id", "default")

    history = get_customer_history(customer_id)
    ticket["history"] = history

    plan = create_plan(ticket)
    log_step(ticket_id, {"plan": plan})

    results = await execute_plan(plan, ticket)
    log_step(ticket_id, {"execution": results})

    decision = decide_action(ticket, results)
    log_step(ticket_id, {"decision": decision})

    update_memory(customer_id, {
        "ticket": ticket,
        "decision": decision
    })

    return decision