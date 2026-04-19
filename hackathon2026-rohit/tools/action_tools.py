# starter file
from tools.tool_failures import simulate_failure

def check_refund_eligibility(ticket):
    simulate_failure()
    return {"eligible": True}

def issue_refund(order_id, amount):
    return {"status": "refund issued"}

def send_reply(ticket_id, message):
    return {"status": "sent"}

def escalate(ticket_id, summary):
    return {"status": "escalated"}