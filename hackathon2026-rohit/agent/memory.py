memory = {}

def update_memory(customer_id, data):
    if customer_id not in memory:
        memory[customer_id] = []
    memory[customer_id].append(data)

def get_customer_history(customer_id):
    return memory.get(customer_id, [])