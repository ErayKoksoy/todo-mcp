from mcp.server.fastmcp import FastMCP

mcp = FastMCP("todo")

@mcp.tool()
def say_hello(name: str)-> str:
    """Say hello to someone."""
    return f"Hello, {name}!"

if __name__ == "__main__":
    mcp.run(transport="stdio")