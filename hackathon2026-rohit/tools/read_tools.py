# starter file
from tools.tool_failures import simulate_failure

def get_order(ticket):
    simulate_failure()
    return {"status": "delayed", "order_id": ticket.get("order_id", 123)}

def get_customer(ticket):
    simulate_failure()
    return {"name": "Rohit", "tier": "gold"}

def search_knowledge_base(ticket):
    return {"answer": "Your issue is being resolved based on policy"}