import requests
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("weather")

@mcp.tool()
def get_weather(city: str) -> str:
    """Get the current weather for a city."""
    return requests.get(f"https://wttr.in/{city}?format=3", timeout=10).text

if __name__ == "__main__":
    mcp.run(transport="stdio")