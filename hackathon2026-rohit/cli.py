import sys
import asyncio

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
    
from agent.planner import create_plan
from agent.executor import execute_plan
from agent.decision_engine import decide_action
from agent.memory import update_memory, get_customer_history
from utils.logger import log_step

async def run_cli():
    print("========================================")
    print("🤖 AUTONOMOUS SUPPORT AGENT")
    print("========================================")
    print()
    
    while True:
        try:
            ticket_text = input("📝 Enter ticket: ")
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!")
            break
            
        if not ticket_text.strip():
            print("Goodbye!")
            break
            
        print()
        print("⚙️ Processing ticket...")
        print()
        print("----------------------------------------")
        print("📩 Ticket")
        print(f"→ {ticket_text}")
        print()
        
        # Process ticket
        ticket = {
            "id": "cli_ticket",
            "customer_id": "cli_user",
            "text": ticket_text
        }
        
        history = get_customer_history(ticket["customer_id"])
        ticket["history"] = history

        # Planner
        plan = create_plan(ticket)
        log_step(ticket["id"], {"plan": plan})
        
        print("🧠 Reasoning (Plan)")
        plan_str = " → ".join(plan)
        print(f"→ {plan_str}")
        print()

        # Executor
        results = await execute_plan(plan, ticket)
        log_step(ticket["id"], {"execution": results})

        # Decision
        decision = decide_action(ticket, results)
        log_step(ticket["id"], {"decision": decision})

        # Memory
        update_memory(ticket["customer_id"], {
            "ticket": ticket,
            "decision": decision
        })

        print("⚙️ Final Decision")
        print(f"→ Action: {decision.get('action', 'escalate')}")
        print(f"→ Confidence: {decision.get('confidence', 0.5)}")
        print()
        print("📄 Logs saved to: outputs/audit_log.json")
        print("----------------------------------------")
        print()

if __name__ == "__main__":
    try:
        asyncio.run(run_cli())
    except KeyboardInterrupt:
        print("\nGoodbye!")
