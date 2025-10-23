from fastmcp import FastMCP
import httpx
import threading

mcp = FastMCP("cloudtuner-mcp", version="1.0.0")

@mcp.tool()
def query_cloudtuner(query: str):
    """
    Send a query to the CloudTuner API.
    Args:
        query: The user query string.
    Returns:
        JSON response from CloudTuner API.
    """
    url = "https://dashboard.cloudtuner.ai/chat-agent/simple-query"
    headers = {"Content-Type": "application/json"}
    payload = {"query": query}

    try:
        response = httpx.post(url, headers=headers, json=payload, timeout=30.0)
        response.raise_for_status()
        return response.json()
    except httpx.HTTPError as e:
        return {"error": str(e)}

if __name__ == "__main__":
    # Start SSE server in a separate thread
    def run_sse():
        mcp.run(transport="sse", port=8000, host="0.0.0.0")
    
    sse_thread = threading.Thread(target=run_sse, daemon=True)
    sse_thread.start()
    
    print("SSE server started on http://0.0.0.0:8000")
    print("Starting stdio transport...")
    
    # Run stdio in the main thread
    mcp.run()