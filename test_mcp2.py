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

# Wait for response with timeout
start = time.time()
response = ""
while time.time() - start < 5:
    if select.select([proc.stdout], [], [], 0.1)[0]:
        line = proc.stdout.readline()
        if line:
            response += line
            print(f"Received: {line[:100]}")
            break

print(f"Initialize response: {response[:200] if response else 'No response'}")

# Send tools/list request
tools_request = {
    "jsonrpc": "2.0",
    "id": 2,
    "method": "tools/list"
}

print("\nSending tools/list request...")
proc.stdin.write(json.dumps(tools_request) + "\n")
proc.stdin.flush()

# Wait for response with timeout
start = time.time()
response = ""
while time.time() - start < 5:
    if select.select([proc.stdout], [], [], 0.1)[0]:
        line = proc.stdout.readline()
        if line:
            response += line
            print(f"Received: {line[:100]}")
            break

print(f"Tools response: {response[:200] if response else 'No response'}")

# Clean up
proc.terminate()
try:
    proc.wait(timeout=5)
except:
    proc.kill()
    proc.wait()
print("Test completed")