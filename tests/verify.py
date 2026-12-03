"""Check the daily-loop vault: pull ledger matches disk, raw/ untouched, wiki still well formed, briefing complete, connectors and sync work."""
import hashlib, json, os, re, subprocess, sys
here = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(here)
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
for line in open("tests/part1-raw.sha256"): h, p = line.split(); assert sha(p) == h, f"{p} was modified"
ledger = json.load(open("sources/.pulled.json")); assert len(ledger) == 4
for src, e in ledger.items(): assert e["ingested"] and sha(src) == e["sha256"] == sha(e["raw"]), f"{src}: ledger, source and raw copy disagree"
pages = {f[:-3] for f in os.listdir("wiki") if f.endswith(".md") and f not in ("index.md", "log.md")}; index = open("wiki/index.md").read(); log = open("wiki/log.md").read()
for p in sorted(pages):
    t = open(f"wiki/{p}.md").read(); assert "## Sources" in t and re.search(r"raw/[\w.-]+\.md", t.split("## Sources")[1]), f"{p}: no sources"
    for l in re.findall(r"\[\[([^\]|#]+)", t): assert l.strip() in pages, f"{p}: broken link {l}"
    assert f"[[{p}]]" in index, f"{p} missing from index"
assert all(r in log for r in os.listdir("raw")), "a raw file is missing from the log"
b = open("briefings/2026-12-04.md").read()
for h in ("## Schedule", "## Top three priorities", "## Calendar clashes", "## Debrief"): assert h in b, h
assert len(re.findall(r"^\d\. ", b, re.M)) == 3 and "Bake test" in b and "[[" in b
assert {"pull-sources", "briefing", "debrief"} <= {f[:-3] for f in os.listdir(".claude/commands")}
p = subprocess.Popen([sys.executable, "lifedata_mcp.py", "data"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
def rpc(i, m, a=None): p.stdin.write(json.dumps({"jsonrpc": "2.0", "id": i, "method": m, "params": a or {}}) + "\n"); p.stdin.flush(); return json.loads(p.stdout.readline())["result"]
rpc(1, "initialize", {}); ev = rpc(2, "tools/call", {"name": "calendar_events", "arguments": {"date": "2026-12-04"}})["content"][0]["text"]
assert "Bake test" in ev and len(json.loads(ev)) == 3 and "open" in rpc(3, "tools/call", {"name": "tasks_list", "arguments": {"status": "open"}})["content"][0]["text"]; p.stdin.close()
assert "SYNC OK" in subprocess.run(["sh", "sync_test.sh"], capture_output=True, text=True).stdout
print("DAILY LOOP OK")
