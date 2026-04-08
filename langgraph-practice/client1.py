import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import ToolMessage

load_dotenv()

SERVERS = {
    "onboard-offboard-mcp": {
        "transport": "streamable_http",
        "url": "http://0.0.0.0:8000/mcp"
    },
    "xc2-mcp": {
        "transport": "streamable_http",
        "url": "http://0.0.0.0:8001/mcp"
    }
}

async def main():
    client = MultiServerMCPClient(SERVERS)
    tools = await client.get_tools()

    named_tools = {}
    for tool in tools:
        named_tools[tool.name] = tool

    print(f"Available tools: {named_tools.keys()}")

    llm = ChatOpenAI()
    llm_with_tools = llm.bind_tools(tools)

    # prompt = "Validate that the offboarding of a resident is successful or not in the location id: 247117738"
    prompt = "Give me the Unit Information of the location id: 247117738"
    response = await llm_with_tools.ainvoke(prompt)

    if not getattr(response, "tool_calls", None):
        print("\nLLM Reply: ", response.content)
        return

    selected_tool = response.tool_calls[0]["name"]
    selected_tool_args = response.tool_calls[0]["args"]
    selected_tool_id = response.tool_calls[0]["id"]

    tool_result = await named_tools[selected_tool].ainvoke(selected_tool_args)

    tool_message = ToolMessage(
        content=tool_result,
        tool_call_id=selected_tool_id
    )

    final_response = await llm_with_tools.ainvoke([prompt, response, tool_message])
    print(final_response.content)

if __name__ == "__main__":
    asyncio.run(main())