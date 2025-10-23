#!/usr/bin/env python3
"""
Test script to verify MCP server is working correctly
Run this to check if your MCP server responds properly
"""
import json
import subprocess
import sys
import time

def test_mcp_server_health():
    """Test if the MCP server starts and responds correctly"""
    print("🔍 Testing MCP Server Health...")
    
    try:
        # Test if the server can start
        process = subprocess.Popen(
            ["uv", "run", "python", "main.py"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            cwd="/home/batman/Desktop/MCP"
        )
        
        # Give it a moment to start
        time.sleep(2)
        
        # Send a simple ping
        ping_request = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": "2024-11-05",
                "capabilities": {},
                "clientInfo": {"name": "test", "version": "1.0.0"}
            }
        }
        
        process.stdin.write(json.dumps(ping_request) + "\n")
        process.stdin.flush()
        
        # Read response with timeout
        try:
            response = process.stdout.readline()
            if response:
                result = json.loads(response)
                if "result" in result:
                    print("✅ MCP Server is responding correctly!")
                    print(f"   Server: {result['result'].get('serverInfo', {}).get('name', 'Unknown')}")
                    print(f"   Version: {result['result'].get('serverInfo', {}).get('version', 'Unknown')}")
                    return True
        except json.JSONDecodeError:
            print("❌ Invalid JSON response from server")
            return False
        except Exception as e:
            print(f"❌ Error reading server response: {e}")
            return False
        finally:
            process.terminate()
            
    except Exception as e:
        print(f"❌ Failed to start MCP server: {e}")
        return False
    
    return False

def test_cursor_config():
    """Test if the Cursor MCP configuration is valid"""
    print("\n🔍 Testing Cursor MCP Configuration...")
    
    try:
        with open("/home/batman/.cursor/mcp.json", "r") as f:
            config = json.load(f)
        
        if "mcpServers" in config and "cloudtuner-mcp" in config["mcpServers"]:
            server_config = config["mcpServers"]["cloudtuner-mcp"]
            print("✅ Cursor MCP configuration found!")
            print(f"   Command: {server_config.get('command', 'N/A')}")
            print(f"   Args: {server_config.get('args', [])}")
            return True
        else:
            print("❌ cloudtuner-mcp server not found in configuration")
            return False
            
    except FileNotFoundError:
        print("❌ MCP configuration file not found at /home/batman/.cursor/mcp.json")
        return False
    except json.JSONDecodeError:
        print("❌ Invalid JSON in MCP configuration file")
        return False
    except Exception as e:
        print(f"❌ Error reading MCP configuration: {e}")
        return False

def main():
    print("🚀 CloudTuner MCP Server Integration Test")
    print("=" * 50)
    
    # Test 1: Cursor configuration
    config_ok = test_cursor_config()
    
    # Test 2: Server health
    server_ok = test_mcp_server_health()
    
    print("\n" + "=" * 50)
    print("📋 Test Results:")
    print(f"   Cursor Config: {'✅ PASS' if config_ok else '❌ FAIL'}")
    print(f"   Server Health: {'✅ PASS' if server_ok else '❌ FAIL'}")
    
    if config_ok and server_ok:
        print("\n🎉 All tests passed! Your MCP server should work in Cursor.")
        print("\n📝 Next steps:")
        print("   1. Restart Cursor completely")
        print("   2. Open a new chat/conversation")
        print("   3. Try asking: 'Use the CloudTuner tool to query something'")
        print("   4. Or ask: 'What tools are available?'")
    else:
        print("\n⚠️  Some tests failed. Please fix the issues above.")
        sys.exit(1)

if __name__ == "__main__":
    main()
