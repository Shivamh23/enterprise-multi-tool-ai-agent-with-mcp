import os
from dotenv import load_dotenv
load_dotenv()

if not os.getenv("GROQ_API_KEY"):
    raise ValueError("GROQ_API_KEY is missing. Please check your .env file.")

from langchain_groq import ChatGroq
from langchain_tavily import TavilySearch
from langchain.agents import create_agent
from langchain.tools import tool

## LLM  & Tavily Search Integration

llm=ChatGroq(model="openai/gpt-oss-120b",temperature=0)
tavily=TavilySearch(max_results=2,topic="general")

@tool
def calculator(expression: str) -> str:
    """Calculate expression using Python's eval function."""
    return str(eval(expression))

agent=create_agent(model=llm, tools=[tavily,calculator], system_prompt="You are a helpful assistant. Be concise and accurate.")

##Streamlit Framework
import streamlit as st

st.title("🤖 Enterprise Multi-Tool AI Assistant")

query = st.text_input("Ask your question")

if st.button("Ask"):

    with st.spinner("Thinking..."):

        response = agent.invoke(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": query
                    }
                ]
            }
        )

    st.success("Done!")

    st.write(response["messages"][-1].content)
