#!/usr/bin/env python3
"""Two stand-in 'everyday tool' connectors over MCP (stdio, JSON-RPC): a calendar read from calendar.json and a task list from tasks.json.
Usage: lifedata_mcp.py <data-dir>. Read-only, so a briefing can't change anything."""
import datetime as dt, json, os, sys
D = sys.argv[1] if len(sys.argv) > 1 else "."
def data(n): return json.load(open(os.path.join(D, n)))

def call(name, a):
    if name == "calendar_events":
        day = a.get("date") or dt.date.today().isoformat()
        ev = [e for e in data("calendar.json") if e["start"].startswith(day)]
        return json.dumps(sorted(ev, key=lambda e: e["start"]), indent=1) if ev else f"no events on {day}"
    if name == "tasks_list":
        t = data("tasks.json"); st = a.get("status")
        return json.dumps([x for x in t if not st or x["status"] == st], indent=1)
    raise ValueError(f"unknown tool {name}")

OBJ = lambda p: {"type": "object", "properties": p, "required": []}
TOOLS = [("calendar_events", "List calendar events for a date (YYYY-MM-DD, default today).", OBJ({"date": {"type": "string"}})),
         ("tasks_list", "List tasks, optionally filtered by status (open, doing, done).", OBJ({"status": {"type": "string"}}))]

def handle(m):
    meth = m.get("method")
    if meth == "initialize": return {"protocolVersion": m["params"].get("protocolVersion", "2025-03-26"), "capabilities": {"tools": {}}, "serverInfo": {"name": "lifedata", "version": "0.1"}}
    if meth == "tools/list": return {"tools": [{"name": n, "description": d, "inputSchema": s} for n, d, s in TOOLS]}
    if meth == "tools/call":
        try: return {"content": [{"type": "text", "text": call(m["params"]["name"], m["params"].get("arguments") or {})}]}
        except Exception as e: return {"content": [{"type": "text", "text": f"error: {e}"}], "isError": True}
    return {} if meth == "ping" else None

if __name__ == "__main__":
    for line in sys.stdin:
        if not line.strip(): continue
        m = json.loads(line); r = handle(m)
        if m.get("id") is None: continue
        sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": m["id"], **({"result": r} if r is not None else {"error": {"code": -32601, "message": "unknown method"}})}) + "\n"); sys.stdout.flush()
