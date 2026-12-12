#!/usr/bin/env python3
"""
TTFT meter - measures Time To First Token vs total time.

Three modes:
  --demo                     No key, no server. Simulates a slow sequential chain
                             vs a routed + parallel + streamed one, so you SEE the lesson.
  --url URL --message TEXT   Times any HTTP endpoint (e.g. your n8n tutor webhook).
                             TTFT = first byte of the response body arriving.
  --openai-base URL --model M  Times an OpenAI-compatible streaming chat API
                             (Groq, OpenAI, ...). Key read from env var API_KEY.

Examples:
  python main.py --demo
  python main.py --url https://flow.titanstudy.com/webhook/tutor --message "Explain question 4" --runs 5
  API_KEY=gsk_... python main.py --openai-base https://api.groq.com/openai/v1 --model llama-3.1-8b-instant --message "Classify: I can't log in"
"""
import argparse
import asyncio
import json
import os
import statistics
import sys
import time

GOOD_TTFT = 0.4     # lesson target: user sees movement within 400 ms
BROKEN_AFTER = 4.0  # lesson: users assume it's broken after ~4 s


def verdict(ttft: float) -> str:
    if ttft <= GOOD_TTFT:
        return "GREAT - feels instant"
    if ttft <= 1.5:
        return "OK - visible movement quickly"
    if ttft < BROKEN_AFTER:
        return "SLOW - users getting nervous"
    return "LATENCY TRAP - users think it's broken"


def report(name, ttfts, totals):
    t, tot = statistics.median(ttfts), statistics.median(totals)
    print(f"\n== {name} ==")
    print(f"TTFT median: {t:.2f}s | total median: {tot:.2f}s | runs: {len(ttfts)}")
    print(f"Verdict: {verdict(t)}")
    if tot > 0 and t / tot > 0.9 and tot > 1.5:
        print("Hint: TTFT ~= total -> you are NOT streaming. Nothing shows until the end.")


# ---------------- demo mode ----------------
async def demo(scale: float):
    """Simulated timings on a virtual clock (exact numbers), with a short real pause per step."""
    clock = 0.0

    async def step(label, seconds, tag):
        nonlocal clock
        clock += seconds
        await asyncio.sleep(seconds * scale)
        print(f"  {tag:<6} | {label:<44} done at {clock:5.2f}s")

    print("Demo: simulated real-world seconds (typical numbers, not measured).\n")

    # BEFORE: synchronous chain, flagship model everywhere, no streaming
    for name, sec in [("classify intent (flagship model)", 2.0), ("vector search", 0.3),
                      ("CRM / student history", 0.8), ("draft answer (flagship)", 9.0),
                      ("critique vs guidelines (flagship)", 6.0), ("final rewrite (flagship)", 8.0)]:
        await step(name, sec, "before")
    total_before = clock
    report("BEFORE: sequential chain, big model everywhere, no streaming", [total_before], [total_before])

    # AFTER
    clock = 0.0
    print()
    await step("status line 'Looking at your question...'", 0.05, "after")
    status_at = clock
    await step("micro-router (8B on Groq, JSON tag)", 0.10, "after")
    # parallel: wall time is the SLOWEST of the two, not the sum
    await step("vector search + history IN PARALLEL", max(0.3, 0.8), "after")
    await step("big model: first token streamed", 0.40, "after")
    first_token = clock
    await step("rest of answer streams (user already reading)", 8.0, "after")
    total_after = clock
    report("AFTER: router + parallel + streaming (time to first REAL words)", [first_token], [total_after])
    print(f"  Optimistic UI: the user saw movement at {status_at:.2f}s.")
    print(f"\nFirst answer words appear {total_before / first_token:.0f}x sooner "
          f"({total_before:.1f}s -> {first_token:.2f}s); whole answer done {total_before - total_after:.1f}s sooner.")


# ---------------- real modes ----------------
def time_stream(make_request, runs):
    import requests  # noqa: F401  (imported lazily so --demo needs nothing installed)
    ttfts, totals = [], []
    for i in range(runs):
        start = time.perf_counter()
        first = None
        with make_request() as r:
            r.raise_for_status()
            for chunk in r.iter_content(chunk_size=None):
                if chunk and first is None:
                    first = time.perf_counter() - start
        total = time.perf_counter() - start
        first = first if first is not None else total
        ttfts.append(first)
        totals.append(total)
        print(f"run {i + 1}: TTFT {first:.2f}s  total {total:.2f}s")
    return ttfts, totals


def main():
    p = argparse.ArgumentParser(description="Measure Time To First Token (TTFT).")
    p.add_argument("--demo", action="store_true")
    p.add_argument("--scale", type=float, default=0.1, help="demo speed scale")
    p.add_argument("--url", help="any endpoint, e.g. n8n webhook")
    p.add_argument("--openai-base", help="OpenAI-compatible base URL")
    p.add_argument("--model", default="llama-3.1-8b-instant")
    p.add_argument("--message", default="Hello")
    p.add_argument("--field", default="message", help="JSON field name for --url mode")
    p.add_argument("--runs", type=int, default=3)
    a = p.parse_args()

    if a.demo:
        asyncio.run(demo(a.scale))
        return

    import requests

    if a.url:
        ttfts, totals = time_stream(
            lambda: requests.post(a.url, json={a.field: a.message}, stream=True, timeout=120), a.runs)
        report(a.url, ttfts, totals)
    elif a.openai_base:
        key = os.environ.get("API_KEY")
        if not key:
            sys.exit("Set API_KEY env var (e.g. your free Groq key from console.groq.com).")
        body = {"model": a.model, "stream": True,
                "messages": [{"role": "user", "content": a.message}]}
        ttfts, totals = time_stream(
            lambda: requests.post(a.openai_base.rstrip("/") + "/chat/completions",
                                  headers={"Authorization": f"Bearer {key}"},
                                  data=json.dumps(body), stream=True, timeout=120), a.runs)
        report(f"{a.model} @ {a.openai_base}", ttfts, totals)
    else:
        p.print_help()


if __name__ == "__main__":
    main()
