# starter file
from tools.read_tools import get_order, get_customer, search_knowledge_base
from tools.action_tools import check_refund_eligibility
from utils.retry import retry_tool

tool_map = {
    "get_order": get_order,
    "get_customer": get_customer,
    "search_knowledge_base": search_knowledge_base,
    "check_refund_eligibility": check_refund_eligibility
}

async def execute_plan(plan, ticket):
    results = {}

    for step in plan:
        try:
            result = await retry_tool(tool_map[step], ticket)
            results[step] = result
        except:
            results[step] = "failed"

    return results