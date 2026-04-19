import asyncio
import json
from agent.orchestrator import process_ticket

def get_priority(ticket):
    text = ticket.get("text", "").lower()

    if "urgent" in text or "not received" in text:
        return 1
    elif "refund" in text:
        return 2
    return 3


async def main():
    print("🚀 Starting agent...")

    try:
        with open("data/tickets.json", "r") as f:
            tickets = json.load(f)
    except Exception as e:
        print("❌ Error loading tickets:", e)
        return

    # 🔥 sort by priority
    tickets.sort(key=get_priority)

    tasks = [process_ticket(ticket) for ticket in tickets]

    results = await asyncio.gather(*tasks)

    print("\n✅ All tickets processed!\n")

    for r in results:
        print("👉 Decision:", r)


if __name__ == "__main__":
    asyncio.run(main())