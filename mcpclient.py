import asyncio
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent

load_dotenv()

async def main():
    client = MultiServerMCPClient({
        "math": {
            "command": "python",
            "args": ["mathserver.py"],
            "transport": "stdio",
        },
        "weather": {
            "command": "python",
            "args": ["weatherserver.py"],
            "transport": "stdio",
        },
    })

    tools = await client.get_tools()
    llm = ChatGroq(model="openai/gpt-oss-20b")
    agent = create_react_agent(llm, tools)

    result = await agent.ainvoke(
        {"messages": [("user", "What is the weather in Delhi and what is 123*321?")]}
    )
    print(result["messages"][-1].content)

asyncio.run(main())