#!/usr/bin/env python3
import subprocess
import json
import sys
import time

# Start the MCP server
proc = subprocess.Popen(
    ["/app/auto-mcp-upload/data/10725/whatsapp-mcp-server/.venv/bin/python", "main.py"],
    cwd="/app/auto-mcp-upload/data/10725/whatsapp-mcp-server",
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True
)

# Send initialize request
init_request = {
    "jsonrpc": "2.0",
    "id": 1,
    "method": "initialize",
    "params": {
        "protocolVersion": "2024-11-05",
        "capabilities": {},
        "clientInfo": {
            "name": "test",
            "version": "1.0"
        }
    }
}

print("Sending initialize request...")
proc.stdin.write(json.dumps(init_request) + "\n")
proc.stdin.flush()

# Wait a bit
time.sleep(1)

# Read response
try:
    response = proc.stdout.readline()
    print(f"Initialize response: {response}")
except:
    print("No response received")

# Send tools/list request
tools_request = {
    "jsonrpc": "2.0",
    "id": 2,
    "method": "tools/list"
}

print("Sending tools/list request...")
proc.stdin.write(json.dumps(tools_request) + "\n")
proc.stdin.flush()

# Wait a bit
time.sleep(2)

# Read response
try:
    response = proc.stdout.readline()
    print(f"Tools response: {response[:200]}...")
    # Try to parse JSON
    data = json.loads(response)
    print(f"Number of tools: {len(data.get('result', {}).get('tools', []))}")
except Exception as e:
    print(f"Error: {e}")

# Clean up
proc.terminate()
proc.wait(timeout=5)
print("Test completed")