# starter file
import asyncio

async def retry_tool(func, ticket, retries=3):
    for i in range(retries):
        try:
            return func(ticket)
        except:
            await asyncio.sleep(2 ** i)
    raise Exception("Tool failed")