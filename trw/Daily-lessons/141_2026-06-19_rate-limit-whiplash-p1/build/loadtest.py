#!/usr/bin/env python3
"""Fire N tutor questions at the SAME moment, then poll until every job finishes.

Standard library only - no pip install needed.
Usage:
  python3 loadtest.py https://flow.titanstudy.com/webhook 15
  (use /webhook-test while the workflow is open in the editor and not yet active)
"""
import json, sys, threading, time, urllib.request, urllib.error

BASE = sys.argv[1].rstrip("/") if len(sys.argv) > 1 else "https://flow.titanstudy.com/webhook"
N = int(sys.argv[2]) if len(sys.argv) > 2 else 15
results = {}

def http(method, url, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        return e.code, {"error": e.read().decode(errors="replace")[:200]}
    except Exception as e:
        return 0, {"error": str(e)}

def ask(i, gate):
    gate.wait()  # every thread waits here, then all fire together
    t0 = time.time()
    code, body = http("POST", f"{BASE}/tutor-ask",
                      {"student_id": f"loadtest-{i}", "question": f"Explain photosynthesis in 3 steps (test {i})"})
    results[i] = {"code": code, "job_id": body.get("job_id"), "reply_ms": int((time.time() - t0) * 1000), "status": body.get("status")}

gate = threading.Event()
threads = [threading.Thread(target=ask, args=(i, gate)) for i in range(N)]
for t in threads: t.start()
start = time.time(); gate.set()
for t in threads: t.join()

print(f"\n== Submit phase: {N} simultaneous requests ==")
for i, r in sorted(results.items()):
    print(f"  #{i:02d} HTTP {r['code']}  {r['reply_ms']:>5} ms  job={r['job_id']}")
bad = [r for r in results.values() if r["code"] != 202]
print("  GOOD: every request got an instant 202 'processing'" if not bad else f"  PROBLEM: {len(bad)} requests did not get 202")

pending = {r["job_id"] for r in results.values() if r["job_id"]}
final = {}
while pending and time.time() - start < 300:
    time.sleep(2)
    for jid in list(pending):
        code, body = http("GET", f"{BASE}/tutor-status?job_id={jid}")
        if body.get("status") in ("done", "failed"):
            final[jid] = (body["status"], time.time() - start); pending.discard(jid)

print(f"\n== Finish phase ==")
for jid, (st, secs) in sorted(final.items(), key=lambda x: x[1][1]):
    print(f"  {st:<6} after {secs:5.1f}s  {jid}")
print(f"  done={sum(1 for s,_ in final.values() if s=='done')}  failed={sum(1 for s,_ in final.values() if s=='failed')}  still waiting={len(pending)}")
print("  GOOD looks like: answers arrive in waves of ~5, zero 'failed', nothing still waiting.")
