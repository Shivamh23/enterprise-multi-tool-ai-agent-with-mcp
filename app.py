from dotenv import load_dotenv
from fastapi import FastAPI
from uuid import uuid4
from langchain_core.tools import tool
from langchain_groq import ChatGroq
from langchain_tavily import TavilySearch
from langgraph.checkpoint.memory import MemorySaver
from langgraph.prebuilt import create_react_agent

load_dotenv()

@tool
def calculator(expression: str) -> str:
    """Calculate expression using Python's eval function."""
    return str(eval(expression))

llm = ChatGroq(model="openai/gpt-oss-20b")
tools = [TavilySearch(max_results=3), calculator]
agent = create_react_agent(llm, tools, checkpointer=MemorySaver())

app = FastAPI()

@app.post("/chat")
def chat(message: str, thread_id: str = None):

    if thread_id is None:
        thread_id = str(uuid4())

    result = agent.invoke(
        {"messages": [("user", message)]},
        config={
            "configurable": {
                "thread_id": thread_id
            }
        },
    )

    return {
        "response": result["messages"][-1].content,
        "thread_id": thread_id
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
