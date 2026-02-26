#!/usr/bin/env python3
import subprocess
import json
import sys
import time
import os
import select

# Start the MCP server
proc = subprocess.Popen(
    ["/app/auto-mcp-upload/data/10725/whatsapp-mcp-server/.venv/bin/python", "main.py"],
    cwd="/app/auto-mcp-upload/data/10725/whatsapp-mcp-server",
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True,
    bufsize=1  # Line buffered
)

def send_request(req):
    proc.stdin.write(json.dumps(req) + "\n")
    proc.stdin.flush()

def wait_for_response(timeout=5):
    start = time.time()
    response = ""
    while time.time() - start < timeout:
        if select.select([proc.stdout], [], [], 0.1)[0]:
            line = proc.stdout.readline()
            if line:
                response += line
                return response
    return None

# 1. Send initialize request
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

print("1. Sending initialize request...")
send_request(init_request)
response = wait_for_response(5)
print(f"   Response: {response[:100] if response else 'No response'}")

# 2. Send initialized notification
initialized_notification = {
    "jsonrpc": "2.0",
    "method": "notifications/initialized"
}

print("\n2. Sending initialized notification...")
send_request(initialized_notification)
time.sleep(0.5)

# 3. Send tools/list request
tools_request = {
    "jsonrpc": "2.0",
    "id": 2,
    "method": "tools/list"
}

print("\n3. Sending tools/list request...")
send_request(tools_request)
response = wait_for_response(5)
print(f"   Response: {response[:200] if response else 'No response'}")
if response:
    try:
        data = json.loads(response)
        tools = data.get('result', {}).get('tools', [])
        print(f"   Number of tools: {len(tools)}")
    except:
        pass

# Clean up
proc.terminate()
try:
    proc.wait(timeout=5)
except:
    proc.kill()
    proc.wait()
print("\nTest completed")