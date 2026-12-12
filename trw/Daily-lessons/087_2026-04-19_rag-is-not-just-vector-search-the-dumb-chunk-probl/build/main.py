#!/usr/bin/env python3
"""
Dumb RAG vs Real RAG - a side-by-side demo for the TitanStudy AI tutor.

Shows the "dumb chunk problem" from the lesson, then fixes it with the
three layers the lesson teaches:
    1. Query rewriting   (turn a lazy question into a precise search)
    2. Metadata filtering (hard-block old / wrong-board / wrong-plan chunks)
    3. Re-ranking        (score the 20 candidates, keep only the best few)

Runs with ZERO installs, ZERO API keys, ZERO server:
    python3 main.py --demo
    python3 main.py "how do I do the thing with the return?" \
        --history "I'm on the Premium plan and paid 3 days ago" --plan premium

The rewriter and re-ranker here are simple rule-based STAND-INS so the
demo works offline. In production you swap them for a cheap LLM call
(rewriter) and a rerank model like Cohere Rerank (re-ranker). The real
prompts for that are in prompts.md next to this file.
"""
import argparse
import json
import math
import re
from collections import Counter
from pathlib import Path

KB_PATH = Path(__file__).with_name("knowledge_base.json")

STOPWORDS = set("""a an the is are was were be to of and or in on at for with from by
how do i my me you your it this that what whats which can thing things stuff
about get got does did just so if not no any as into than then""".split())

# --------------------------------------------------------------------------
# Tiny "vector search" stand-in: TF-IDF + cosine similarity.
# Like a real vector DB, it finds text that LOOKS similar. It has no idea
# whether the text is current, for the right product, or actually useful.
# --------------------------------------------------------------------------

def tokens(text):
    text = re.sub(r"'s\b", "", text.lower())  # "what's" -> "what"
    return [w for w in re.findall(r"[a-z0-9]+", text) if w not in STOPWORDS]


class TinyVectorDB:
    def __init__(self, chunks):
        self.chunks = chunks
        df = Counter()
        for c in chunks:
            df.update(set(tokens(c["text"])))
        n = len(chunks)
        self.idf = {w: math.log((n + 1) / (d + 1)) + 1 for w, d in df.items()}
        self.vecs = [self._vec(c["text"]) for c in chunks]

    def _vec(self, text):
        tf = Counter(tokens(text))
        return {w: f * self.idf.get(w, 1.0) for w, f in tf.items()}

    @staticmethod
    def _cos(a, b):
        dot = sum(a[w] * b.get(w, 0) for w in a)
        na = math.sqrt(sum(v * v for v in a.values()))
        nb = math.sqrt(sum(v * v for v in b.values()))
        return dot / (na * nb) if na and nb else 0.0

    def search(self, query, top_k=5, where=None):
        """where = metadata filter dict. Chunks that fail it are invisible."""
        q = self._vec(query)
        hits = []
        for c, v in zip(self.chunks, self.vecs):
            if where and not matches(c["meta"], where):
                continue  # the system is "physically blind" to this chunk
            score = self._cos(q, v)
            if score > 0:
                hits.append((score, c))
        hits.sort(key=lambda h: h[0], reverse=True)
        return hits[:top_k]


def matches(meta, where):
    for key, allowed in where.items():
        if isinstance(allowed, (list, tuple, set)):
            if meta.get(key) not in allowed:
                return False
        elif key == "min_year":
            if meta.get("year", 0) < allowed:
                return False
        elif meta.get(key) != allowed:
            return False
    return True

# --------------------------------------------------------------------------
# LAYER 1 - Query rewriting (rule-based stand-in for a cheap LLM call)
# --------------------------------------------------------------------------

SYNONYMS = {
    "return": ["refund", "return process", "refund eligibility"],
    "money back": ["refund", "refund eligibility"],
    "cancel": ["cancel", "refund", "billing"],
    "osmosis": ["osmosis", "water", "partially permeable membrane"],
    "potato": ["potato", "required practical", "core practical", "osmosis"],
}


def rewrite_query(question, history, student):
    """Use chat history + who the student is to make the search precise."""
    text = f"{history} {question}".lower()
    parts = []
    if "premium" in text or student.get("plan") == "premium":
        if any(w in text for w in ["return", "refund", "money back", "cancel"]):
            parts.append("premium subscription")
    for trigger, extra in SYNONYMS.items():
        if trigger in text:
            parts.extend(extra)
    # keep any real content words the student typed
    parts.extend(tokens(question))
    seen, out = set(), []
    for p in parts:
        if p not in seen:
            seen.add(p)
            out.append(p)
    return " ".join(out) if out else question


def build_filter(rewritten, student):
    """LAYER 2 - Metadata filtering. Hard rules, not suggestions."""
    where = {"status": "active", "min_year": 2026}
    billing_words = ["refund", "return process", "billing", "cancel"]
    if any(w in rewritten for w in billing_words):
        where["category"] = "billing"
        where["plan"] = [student.get("plan", "all"), "all"]
    else:
        where["category"] = "syllabus"
        if student.get("exam_board"):
            where["exam_board"] = [student["exam_board"], "any"]
        if student.get("subject"):
            where["subject"] = [student["subject"], "any"]
    return where

# --------------------------------------------------------------------------
# LAYER 3 - Re-ranking (rule-based stand-in for Cohere Rerank / an LLM judge)
# --------------------------------------------------------------------------

def rerank(question, rewritten, candidates, keep=3, min_score=0.25, rel_cutoff=0.75):
    """Score each candidate on 'does this ANSWER the question', not 'does it look similar'."""
    need = set(tokens(rewritten))
    scored = []
    for _, c in candidates:
        have = set(tokens(c["text"]))
        coverage = len(need & have) / max(len(need), 1)
        # bonus if the chunk names the exact multi-word concept the rewrite asked for
        phrases = [p for p in re.split(r"\s{2,}|,", rewritten) if " " in p]
        phrase_hits = sum(1 for p in phrases if p in c["text"].lower())
        score = round(coverage + 0.1 * phrase_hits, 3)
        scored.append((score, c))
    scored.sort(key=lambda s: s[0], reverse=True)
    if not scored:
        return []
    top = scored[0][0]
    # throw away weak chunks: below an absolute floor, or far behind the best one
    return [s for s in scored if s[0] >= min_score and s[0] >= rel_cutoff * top][:keep]

# --------------------------------------------------------------------------
# Pipelines
# --------------------------------------------------------------------------

def dumb_rag(db, question):
    return db.search(question, top_k=5)


def real_rag(db, question, history, student):
    rewritten = rewrite_query(question, history, student)
    where = build_filter(rewritten, student)
    candidates = db.search(rewritten, top_k=20, where=where)
    best = rerank(question, rewritten, candidates)
    return rewritten, where, candidates, best


def show(label, hits, expected=None, empty_msg="(nothing found)"):
    print(f"  {label}")
    if not hits:
        print(f"    {empty_msg}")
    for score, c in hits:
        m = c["meta"]
        if m["status"] == "archived" or m["year"] < 2026:
            flag = f"  <-- BAD: out of date ({m['year']}, {m['status']})"
        elif expected and c["id"] != expected:
            flag = "  <-- NOISE: wrong product/board/topic"
        elif expected:
            flag = "  <-- the right answer"
        else:
            flag = ""
        print(f"    {score:.3f}  {c['id']:<26} year={m['year']} plan={m['plan']} "
              f"board={m['exam_board']}{flag}")


def run(db, question, history, student, expected=None):
    print("=" * 78)
    print(f"STUDENT: {student}")
    print(f"HISTORY: {history or '(none)'}")
    print(f"QUESTION: {question}")
    print("-" * 78)
    show("DUMB RAG - top 5 'similar' chunks sent straight to the AI:", dumb_rag(db, question),
         expected, "(search found NOTHING - the lazy words don't appear in any document)")
    rewritten, where, candidates, best = real_rag(db, question, history, student)
    print()
    print(f"  REAL RAG step 1 - rewritten query: {rewritten!r}")
    print(f"  REAL RAG step 2 - metadata filter: {where}")
    print(f"  REAL RAG step 2 - candidates that survived the filter: {len(candidates)}")
    show("REAL RAG step 3 - after re-ranking, what the AI actually sees:", best,
         expected, "(nothing good enough - tutor must say 'not sure, contact support')")
    print()


DEMOS = [
    # (question, chat history, student profile, id of the chunk that SHOULD answer)
    ("what's the refund policy",
     "Student: I bought the Premium plan 3 days ago.",
     {"plan": "premium"}, "refund-2026-premium"),
    ("how do I do the thing with the return?",
     "Student: I upgraded to Premium last week but I'm not using it much.",
     {"plan": "premium"}, "refund-2026-premium"),
    ("explain osmosis and the potato practical",
     "",
     {"plan": "free", "exam_board": "edexcel", "subject": "biology"}, "bio-osmosis-edexcel-2026"),
    ("can I get my money back",
     "",
     {"plan": "quizpack"}, "refund-2026-quizpack"),
]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("question", nargs="?", help="what the student typed")
    ap.add_argument("--history", default="", help="earlier chat messages, as one string")
    ap.add_argument("--plan", default="all", help="premium | free | quizpack")
    ap.add_argument("--board", default=None, help="aqa | edexcel")
    ap.add_argument("--subject", default=None, help="biology | chemistry ...")
    ap.add_argument("--demo", action="store_true", help="run the 4 built-in TitanStudy examples")
    ap.add_argument("--kb", default=str(KB_PATH), help="path to a knowledge_base.json")
    args = ap.parse_args()

    db = TinyVectorDB(json.loads(Path(args.kb).read_text(encoding="utf-8")))

    if args.demo or not args.question:
        for q, h, s, exp in DEMOS:
            run(db, q, h, s, exp)
        return
    student = {"plan": args.plan}
    if args.board:
        student["exam_board"] = args.board
    if args.subject:
        student["subject"] = args.subject
    run(db, args.question, args.history, student)


if __name__ == "__main__":
    main()
