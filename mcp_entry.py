"""Optional standard MCP stdio adapter. Install the official mcp package first."""
from mcp.server.fastmcp import FastMCP
from demo import dispatch

mcp = FastMCP("kronos-model-serving-portfolio")

@mcp.tool()
def demo_forecast(resolution: str = "medium", as_of: int = 100) -> dict:
    """Return a synthetic score for a synthetic sequence."""
    return dispatch("forecast", resolution, as_of)

@mcp.tool()
def demo_composite(as_of: int = 100) -> dict:
    """Average two deterministic scores from the mock backend."""
    return dispatch("composite", as_of=as_of)

@mcp.tool()
def demo_bars(resolution: str = "medium", as_of: int = 100) -> dict:
    """Read synthetic closing values."""
    return dispatch("bars", resolution, as_of)

@mcp.tool()
def demo_status() -> dict:
    """Describe the mock backend and allowed resolutions."""
    return dispatch("status")

if __name__ == "__main__":
    mcp.run(transport="stdio")
