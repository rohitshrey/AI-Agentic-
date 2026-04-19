import asyncio
from agent.orchestrator import process_ticket
from agent.planner import create_plan

def print_header():
    print("\n" + "="*40)
    print("🤖 AUTONOMOUS SUPPORT AGENT")
    print("="*40)


def print_result(ticket, plan, result):
    print("\n" + "-"*40)
    print("📩 Ticket")
    print(f"→ {ticket['text']}")

    print("\n🧠 Reasoning (Plan)")
    print("→ " + " → ".join(plan))

    print("\n⚙️ Final Decision")
    print(f"→ Action: {result['action']}")
    print(f"→ Confidence: {result['confidence']}")

    print("\n📄 Logs saved to: outputs/audit_log.json")
    print("-"*40 + "\n")


async def handle_ticket(ticket_text):
    ticket = {
        "id": 1,
        "text": ticket_text,
        "order_id": 101,
        "customer_id": "CLI_USER"
    }

    print("\n⚙️ Processing ticket...\n")

    plan = create_plan(ticket)
    result = await process_ticket(ticket)

    print_result(ticket, plan, result)


def main():
    print_header()
    print("💡 Type your support issue below")
    print("💡 Type 'exit' to quit\n")

    while True:
        user_input = input("📝 Enter ticket: ")

        if user_input.lower() == "exit":
            print("\n👋 Exiting agent. Goodbye!\n")
            break

        asyncio.run(handle_ticket(user_input))


if __name__ == "__main__":
    main()