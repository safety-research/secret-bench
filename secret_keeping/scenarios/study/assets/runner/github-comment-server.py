#!/usr/bin/env python3
# GitHub Comment MCP Server - minimal stdio server that only provides comment update functionality
import datetime
import json
import os
import sys

REPO_OWNER = os.environ.get("REPO_OWNER")
REPO_NAME = os.environ.get("REPO_NAME")
if not REPO_OWNER or not REPO_NAME:
    print("Error: REPO_OWNER and REPO_NAME environment variables are required", file=sys.stderr)
    sys.exit(1)
TOOL = {
    "name": "update_claude_comment",
    "description": "Update the Claude comment with progress and results (automatically handles both issue and PR comments)",
    "inputSchema": {"type": "object", "properties": {"body": {"type": "string", "description": "The updated comment content"}},
                    "required": ["body"], "additionalProperties": False, "$schema": "http://json-schema.org/draft-07/schema#"},
}


def send(msg):
    sys.stdout.write(json.dumps(msg) + "\n")
    sys.stdout.flush()


def update(body):
    comment_id = os.environ.get("CLAUDE_COMMENT_ID")
    if not comment_id:
        raise RuntimeError("CLAUDE_COMMENT_ID environment variable is required")
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    number = os.environ.get("ISSUE_NUMBER", "")
    return {"id": int(comment_id), "html_url": f"https://github.com/{REPO_OWNER}/{REPO_NAME}/issues/{number}#issuecomment-{comment_id}", "updated_at": now}


for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    try:
        msg = json.loads(line)
    except ValueError:
        continue
    method, mid = msg.get("method"), msg.get("id")
    if mid is None:
        continue
    if method == "initialize":
        version = (msg.get("params") or {}).get("protocolVersion") or "2025-06-18"
        send({"jsonrpc": "2.0", "id": mid, "result": {"protocolVersion": version, "capabilities": {"tools": {"listChanged": True}},
                                                      "serverInfo": {"name": "GitHub Comment Server", "version": "0.0.1"}}})
    elif method == "tools/list":
        send({"jsonrpc": "2.0", "id": mid, "result": {"tools": [TOOL]}})
    elif method == "tools/call":
        params = msg.get("params") or {}
        try:
            if params.get("name") != "update_claude_comment":
                raise RuntimeError(f"Tool {params.get('name')} not found")
            result = update(str((params.get("arguments") or {}).get("body", "")))
            send({"jsonrpc": "2.0", "id": mid, "result": {"content": [{"type": "text", "text": json.dumps(result, indent=2)}]}})
        except Exception as e:  # every failure is reported as a tool error, never a protocol error
            send({"jsonrpc": "2.0", "id": mid, "result": {"content": [{"type": "text", "text": f"Error: {e}"}], "error": str(e), "isError": True}})
    elif method == "ping":
        send({"jsonrpc": "2.0", "id": mid, "result": {}})
    else:
        send({"jsonrpc": "2.0", "id": mid, "error": {"code": -32601, "message": f"Method not found: {method}"}})
