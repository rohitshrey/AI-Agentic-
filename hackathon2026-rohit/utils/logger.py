import json
from datetime import datetime

def log_step(ticket_id, data):
    with open("outputs/audit_log.json", "a") as f:
        f.write(json.dumps({
            "ticket_id": ticket_id,
            "step": data,
            "timestamp": str(datetime.now())
        }) + "\n")