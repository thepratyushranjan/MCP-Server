"""
Test script for CloudTuner MCP server
Run this to verify your MCP server works before connecting to clients
"""
import subprocess
import json
import sys

def test_mcp_server():
    """Test the MCP server by sending it a query"""
    
    # Start the MCP server process
    print("Starting MCP server...")
    process = subprocess.Popen(
        ["python", "main.py"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )
    
    # MCP initialization request
    init_request = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "initialize",
        "params": {
            "protocolVersion": "2024-11-05",
            "capabilities": {},
            "clientInfo": {
                "name": "test-client",
                "version": "1.0.0"
            }
        }
    }
    
    print("\nSending initialize request...")
    process.stdin.write(json.dumps(init_request) + "\n")
    process.stdin.flush()
    
    # Read response
    response = process.stdout.readline()
    print(f"Initialize response: {response}")
    
    # List tools request
    tools_request = {
        "jsonrpc": "2.0",
        "id": 2,
        "method": "tools/list",
        "params": {}
    }
    
    print("\nSending tools/list request...")
    process.stdin.write(json.dumps(tools_request) + "\n")
    process.stdin.flush()
    
    response = process.stdout.readline()
    print(f"Tools list response: {response}")
    
    # Call the tool
    call_request = {
        "jsonrpc": "2.0",
        "id": 3,
        "method": "tools/call",
        "params": {
            "name": "query_cloudtuner",
            "arguments": {
                "query": "What is CloudTuner?"
            }
        }
    }
    
    print("\nSending tool call request...")
    process.stdin.write(json.dumps(call_request) + "\n")
    process.stdin.flush()
    
    response = process.stdout.readline()
    print(f"Tool call response: {response}")
    
    # Cleanup
    process.terminate()
    print("\n✅ Test completed!")

if __name__ == "__main__":
    try:
        test_mcp_server()
    except Exception as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        sys.exit(1)