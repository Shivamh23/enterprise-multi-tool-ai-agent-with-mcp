# Enterprise Multi-Tool AI Agent with MCP Integration

An AI-powered multi-tool assistant integrating **Model Context Protocol (MCP), LangChain, LangGraph, Groq, Tavily Search, FastAPI, and Streamlit** to perform web searches, mathematical calculations, and weather-related queries.

The project explores three approaches to building AI-powered tool-using applications: MCP-based tool integration, a FastAPI-based agent service, and a standalone Streamlit AI agent.

## Project Overview

This project consists of three independent implementations:

### 1. MCP Integration – Weather & Calculator Servers

Implements Model Context Protocol (MCP) to connect an AI agent with external tools through dedicated MCP servers.

**Features:**
- Calculator MCP server with addition and multiplication tools.
- Weather MCP server for retrieving current weather information.
- MultiServerMCPClient for connecting multiple MCP servers.
- LangGraph ReAct agent for tool orchestration.
- Groq LLM integration.

**Technologies:** Python, MCP, FastMCP, LangChain MCP Adapters, LangGraph, Groq.

### 2. FastAPI – Tavily Search & Calculator Agent

A tool-using AI agent exposed through a FastAPI backend.

**Features:**
- Tavily Search integration for web information retrieval.
- Calculator tool for mathematical operations.
- Groq-powered LLM.
- LangGraph ReAct agent.
- MemorySaver checkpointing for conversation state.
- REST API endpoint for processing user queries.
- Streamlit chat client for interacting with the API.

**Technologies:** FastAPI, LangGraph, LangChain, Tavily, Groq, Streamlit.

### 3. Standalone Streamlit Multi-Tool AI Agent

A Streamlit application that allows users to interact directly with an AI agent.

**Features:**
- Natural language query interface.
- Tavily-powered web search.
- Calculator tool for mathematical calculations.
- LLM-based tool selection and orchestration.
- Interactive Streamlit interface.

**Technologies:** Python, LangChain, Groq, Tavily Search, Streamlit.

## Project Structure

```text
enterprise-multi-tool-ai-agent-with-mcp/
│
├── mathserver.py
├── weatherserver.py
├── mcpclient.py
│
├── app.py
├── client.py
├── agent.py
│
├── requirements.txt
├── pyproject.toml
├── .gitignore
└── README.md
```

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| LLM | Groq |
| Agent Frameworks | LangChain, LangGraph |
| Tool Integration | MCP, FastMCP |
| Web Search | Tavily Search |
| Backend | FastAPI |
| Frontend | Streamlit |
| API Communication | REST API |
| Environment Management | python-dotenv |

## Installation & Setup

**1. Clone the repository**

```bash
git clone https://github.com/Shivamh23/enterprise-multi-tool-ai-agent-with-mcp.git

cd enterprise-multi-tool-ai-agent-with-mcp
```

**2. Create a virtual environment**

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Configure environment variables**

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Never upload your `.env` file or expose API credentials publicly.

## Running the Applications

### A. MCP Weather & Calculator Agent

Run from the project root:

```bash
python mcpclient.py
```

Ensure the MCP client references the correct server filenames and paths.

### B. FastAPI Agent

Start the API server:

```bash
uvicorn app:app --reload --port 8000
```

The API endpoint is:

```text
POST http://127.0.0.1:8000/chat
```

The client sends user queries to the FastAPI application.

Run the Streamlit client in another terminal:

```bash
streamlit run client.py
```

### C. Standalone Streamlit AI Agent

Run:

```bash
streamlit run agent.py
```

This launches the standalone AI assistant interface.

## Example Use Cases

- Retrieve current weather information for a city.
- Perform mathematical calculations using an AI-powered calculator tool.
- Search the web for relevant information using Tavily.
- Process natural language queries through an AI agent.
- Connect multiple external tools using MCP.
- Expose AI agent functionality through a REST API.

## Learning Outcomes

- Building tool-using AI agents with LangChain and LangGraph.
- Understanding Model Context Protocol and MCP server integration.
- Connecting multiple tools to an AI agent.
- Developing AI-powered backend services using FastAPI.
- Building interactive AI applications using Streamlit.
- Integrating LLMs with external search and computational tools.

## Future Improvements

- Implement safer mathematical expression evaluation.
- Add input validation and error handling.
- Improve conversation memory and session management.
- Introduce agent evaluation and observability.
- Add authentication and API security.
- Improve deployment and production readiness.

---

**Author:** Shivam Saini

**GitHub:** https://github.com/Shivamh23

**Project:** Enterprise Multi-Tool AI Agent with MCP Integration
