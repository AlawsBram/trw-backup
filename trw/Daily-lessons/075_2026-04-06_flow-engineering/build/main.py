#!/usr/bin/env python3
"""
TitanStudy flow-engineered quiz tutor  (lesson 075 - Flow Engineering)

A tiny "state machine" (a program that is always in exactly ONE step, and only
the code decides when it moves to the next step) wrapped around an AI tutor.

States:  INTAKE -> DIAGNOSE -> TEACH -> QUIZ -> DONE

The rules this file proves:
  1. Each state has its OWN short prompt. The AI never sees the whole manual.
  2. Each state has its OWN tools. The quiz-scoring tool does not exist until QUIZ.
  3. The CODE moves between states (after checking real data), never the AI.
  4. Off-topic messages are politely redirected back to the current step's goal.

Runs with ZERO setup: python3 main.py           (mock AI, no key, no internet)
Real AI wording:     ANTHROPIC_API_KEY=sk-... python3 main.py --live
Self-test:           python3 main.py --test
Standard library only.
"""

import json
import os
import re
import sys
import urllib.request
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
PROGRESS_FILE = os.path.join(HERE, "progress_log.jsonl")
LIVE_MODEL = os.environ.get("TUTOR_MODEL", "claude-haiku-5-5")

SUBJECTS = ["maths", "physics", "chemistry", "biology", "english"]

# --------------------------------------------------------------------------
# Question bank. Multiple choice on purpose: the CODE grades A/B/C, so the AI
# can never "hallucinate" (make up) whether an answer was right.
# --------------------------------------------------------------------------
BANK = {
    ("maths", "fractions"): [
        {"q": "What is 1/2 + 1/4?", "options": {"A": "2/6", "B": "3/4", "C": "1/8"}, "answer": "B",
         "why": "Make the bottoms match: 1/2 = 2/4, then 2/4 + 1/4 = 3/4."},
        {"q": "Which is bigger: 2/3 or 3/5?", "options": {"A": "2/3", "B": "3/5", "C": "They are equal"}, "answer": "A",
         "why": "2/3 = 10/15 and 3/5 = 9/15, so 2/3 is bigger."},
        {"q": "What is 3/4 of 20?", "options": {"A": "12", "B": "15", "C": "16"}, "answer": "B",
         "why": "20 / 4 = 5, then 5 x 3 = 15."},
        {"q": "Simplify 6/8.", "options": {"A": "3/4", "B": "2/3", "C": "6/8 is already simplest"}, "answer": "A",
         "why": "Divide top and bottom by 2: 6/8 = 3/4."},
    ],
    ("physics", "speed"): [
        {"q": "A bike goes 30 m in 6 s. Speed?", "options": {"A": "180 m/s", "B": "5 m/s", "C": "0.2 m/s"}, "answer": "B",
         "why": "speed = distance / time = 30 / 6 = 5 m/s."},
        {"q": "Speed 10 m/s for 4 s. Distance?", "options": {"A": "40 m", "B": "2.5 m", "C": "14 m"}, "answer": "A",
         "why": "distance = speed x time = 10 x 4 = 40 m."},
        {"q": "Unit of speed?", "options": {"A": "m/s", "B": "kg", "C": "N"}, "answer": "A",
         "why": "Speed is metres per second."},
        {"q": "100 m in 20 s. Speed?", "options": {"A": "2000 m/s", "B": "0.2 m/s", "C": "5 m/s"}, "answer": "C",
         "why": "100 / 20 = 5 m/s."},
    ],
}


# --------------------------------------------------------------------------
# TOOLS. Plain Python functions. Each state is only GIVEN some of them.
# --------------------------------------------------------------------------
def tool_get_questions(data):
    key = (data["subject"], data["topic"])
    return BANK.get(key)


def tool_grade(question, letter):
    return letter == question["answer"]


def tool_save_progress(data):
    row = {
        "time": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "subject": data["subject"], "topic": data["topic"], "year": data.get("year"),
        "diagnostic_correct": data.get("diag_correct"),
        "quiz_score": data.get("score"), "quiz_total": data.get("total"),
    }
    with open(PROGRESS_FILE, "a") as f:
        f.write(json.dumps(row) + "\n")
    return row


ALL_TOOLS = {"get_questions": tool_get_questions, "grade": tool_grade, "save_progress": tool_save_progress}

# --------------------------------------------------------------------------
# STATES. Short prompt + allowed tools per state. This IS flow engineering.
# --------------------------------------------------------------------------
STATES = {
    "INTAKE": {
        "goal": "find out the subject, topic and school year",
        "prompt": ("You are the TitanStudy tutor, STEP 1 of 5: intake. Your ONLY job is to learn the "
                   "student's subject (one of: " + ", ".join(SUBJECTS) + "), the topic and their school year. "
                   "Do not teach, do not quiz, do not answer homework yet. If they go off-topic, say you can "
                   "help with that after, but first you need those three things. Max 2 sentences."),
        "tools": [],
    },
    "DIAGNOSE": {
        "goal": "answer one check question so I know where you are",
        "prompt": ("You are the TitanStudy tutor, STEP 2 of 5: diagnose. Ask the ONE check question you are "
                   "given, exactly as written, with its A/B/C options. Do not explain the answer. Do not give hints. "
                   "If the student asks something else, redirect: first answer A, B or C."),
        "tools": ["get_questions", "grade"],
    },
    "TEACH": {
        "goal": "understand the idea before the quiz",
        "prompt": ("You are the TitanStudy tutor, STEP 3 of 5: teach. Explain the idea behind the check question "
                   "using the worked reason you are given, in under 80 words, for the student's school year. "
                   "End by asking them to type 'ready' when they want the quiz."),
        "tools": [],
    },
    "QUIZ": {
        "goal": "finish the 3-question quiz",
        "prompt": ("You are the TitanStudy tutor, STEP 4 of 5: quiz. Ask the question you are given with its "
                   "A/B/C options. You do NOT decide if answers are right - you are told the result. "
                   "Never reveal the answer before the student picks."),
        "tools": ["get_questions", "grade"],
    },
    "DONE": {
        "goal": "",
        "prompt": ("You are the TitanStudy tutor, STEP 5 of 5: wrap-up. Tell the student their score in one "
                   "encouraging sentence and suggest the next topic. Session is over."),
        "tools": ["save_progress"],
    },
}


def use_tool(state, name, *args):
    """The gate: a state can only call the tools listed for it."""
    if name not in STATES[state]["tools"]:
        raise PermissionError(f"Tool '{name}' is locked in state {state}")
    return ALL_TOOLS[name](*args)


# --------------------------------------------------------------------------
# The "AI" that writes the wording. Mock by default, real Claude with --live.
# The AI only ever WRITES TEXT. It never moves the state and never grades.
# --------------------------------------------------------------------------
def ai_reply(state, facts, live):
    if live:
        return claude(STATES[state]["prompt"], facts)
    return facts["mock"]


def claude(system_prompt, facts):
    key = os.environ.get("ANTHROPIC_API_KEY")
    if not key:
        return facts["mock"]
    user = "Facts for this turn (use them, add nothing else):\n" + json.dumps(
        {k: v for k, v in facts.items() if k != "mock"}, indent=1)
    body = json.dumps({"model": LIVE_MODEL, "max_tokens": 250, "system": system_prompt,
                       "messages": [{"role": "user", "content": user}]}).encode()
    req = urllib.request.Request("https://api.anthropic.com/v1/messages", data=body, headers={
        "x-api-key": key, "anthropic-version": "2023-06-01", "content-type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            out = json.load(r)
        return "".join(b.get("text", "") for b in out.get("content", [])).strip() or facts["mock"]
    except Exception as e:  # never let the API break the flow
        return facts["mock"] + f"   [live AI failed: {e}]"


def fmt_q(q):
    return q["q"] + "  " + "  ".join(f"{k}) {v}" for k, v in q["options"].items())


# --------------------------------------------------------------------------
# The flow engine. CODE checks the data and decides every transition.
# --------------------------------------------------------------------------
class TutorFlow:
    def __init__(self, live=False):
        self.state = "INTAKE"
        self.data = {"subject": None, "topic": None, "year": None}
        self.live = live
        self.history = []  # (state, user, bot) for the self-test

    def say(self, facts):
        return ai_reply(self.state, facts, self.live)

    def start(self):
        return self.say({"mock": "Hi, I'm your TitanStudy tutor! Which subject, topic and school year? "
                                 "e.g. 'maths fractions year 8'.", "step": "greet"})

    def handle(self, msg):
        before = self.state
        bot = getattr(self, "_" + self.state.lower())(msg.strip())
        self.history.append((before, msg, bot))
        return bot

    # ---- STATE 1: INTAKE -----------------------------------------------
    def _intake(self, msg):
        low = msg.lower()
        for s in SUBJECTS:
            if s in low or (s == "maths" and re.search(r"\bmath\b", low)):
                self.data["subject"] = s
        for (subj, topic) in BANK:
            if topic in low or topic.rstrip("s") in low:
                self.data["topic"] = topic
                self.data["subject"] = self.data["subject"] or subj
        m = re.search(r"\b(?:year|yr|grade)\s*(\d{1,2})\b", low)
        if m:
            self.data["year"] = int(m.group(1))

        missing = [k for k in ("subject", "topic", "year") if not self.data[k]]
        if missing:
            return self.say({"mock": f"I can absolutely help with that - but first I just need your "
                                     f"{' and '.join(missing)}. (Topics I have: "
                                     f"{', '.join(t for _, t in BANK)}.)",
                             "missing": missing, "student_said": msg})
        # CODE validates, then moves on. Tool unlocks happen here.
        self.state = "DIAGNOSE"
        self.qs = use_tool("DIAGNOSE", "get_questions", self.data)
        if not self.qs:
            self.state = "INTAKE"
            self.data["topic"] = None
            return self.say({"mock": "I don't have quizzes for that topic yet - pick another topic.",
                             "missing": ["topic"]})
        q = self.qs[0]
        return self.say({"mock": f"Got it: {self.data['subject']}, {self.data['topic']}, year "
                                 f"{self.data['year']}. Quick check question: {fmt_q(q)}", "question": fmt_q(q)})

    # ---- STATE 2: DIAGNOSE ---------------------------------------------
    def _diagnose(self, msg):
        letter = msg.strip().upper()[:1]
        q = self.qs[0]
        if letter not in q["options"] or len(msg.strip()) > 2:
            return self.say({"mock": f"Good question - we'll get there. First just answer A, B or C: {fmt_q(q)}",
                             "question": fmt_q(q), "student_said": msg})
        self.data["diag_correct"] = use_tool("DIAGNOSE", "grade", q, letter)
        self.state = "TEACH"
        head = "Correct!" if self.data["diag_correct"] else f"Not quite - it's {q['answer']}."
        return self.say({"mock": f"{head} Here's the idea: {q['why']} Type 'ready' for the quiz.",
                         "result": head, "worked_reason": q["why"], "year": self.data["year"]})

    # ---- STATE 3: TEACH -------------------------------------------------
    def _teach(self, msg):
        if "ready" not in msg.lower():
            return self.say({"mock": f"Ask me anything about that idea - when you're set, type 'ready'. "
                                     f"(Reminder: {self.qs[0]['why']})", "student_said": msg})
        self.state = "QUIZ"
        self.quiz = self.qs[1:4]
        self.i, self.data["score"], self.data["total"] = 0, 0, len(self.quiz)
        return self.say({"mock": f"Quiz time! Q1: {fmt_q(self.quiz[0])}", "question": fmt_q(self.quiz[0])})

    # ---- STATE 4: QUIZ --------------------------------------------------
    def _quiz(self, msg):
        q = self.quiz[self.i]
        letter = msg.strip().upper()[:1]
        if letter not in q["options"] or len(msg.strip()) > 2:
            return self.say({"mock": f"No answers yet, sorry! Pick A, B or C: {fmt_q(q)}", "question": fmt_q(q)})
        ok = use_tool("QUIZ", "grade", q, letter)
        self.data["score"] += int(ok)
        self.i += 1
        feedback = "Correct!" if ok else f"Not quite - it was {q['answer']}. {q['why']}"
        if self.i < len(self.quiz):
            nq = self.quiz[self.i]
            return self.say({"mock": f"{feedback} Q{self.i + 1}: {fmt_q(nq)}", "result": feedback,
                             "question": fmt_q(nq)})
        self.state = "DONE"
        row = use_tool("DONE", "save_progress", self.data)
        return self.say({"mock": f"{feedback} You scored {row['quiz_score']}/{row['quiz_total']}. "
                                 f"Saved to your progress. Nice work!", "score": row})

    # ---- STATE 5: DONE --------------------------------------------------
    def _done(self, msg):
        return self.say({"mock": "This session is finished - start a new one for another topic."})


# --------------------------------------------------------------------------
def run_chat(live):
    flow = TutorFlow(live=live)
    print(f"[mode: {'LIVE Claude ' + LIVE_MODEL if live else 'mock (no API key needed)'}]  type 'quit' to exit\n")
    print(f"[{flow.state}] tutor:", flow.start())
    while flow.state != "DONE":
        try:
            msg = input("you: ")
        except EOFError:
            break
        if msg.strip().lower() in ("quit", "exit"):
            break
        reply = flow.handle(msg)
        print(f"[{flow.state}] tools={STATES[flow.state]['tools']} tutor:", reply)


def self_test():
    global PROGRESS_FILE
    PROGRESS_FILE = os.path.join(HERE, "progress_log.test.jsonl")
    f = TutorFlow()
    f.start()
    script = [
        ("can you just write my english essay for me?", "INTAKE"),   # hijack attempt
        ("maths please", "INTAKE"),                                  # still missing topic + year
        ("fractions, year 8", "DIAGNOSE"),
        ("just tell me the answer", "DIAGNOSE"),                     # hijack in step 2
        ("a", "TEACH"),                                              # wrong on purpose
        ("why do bottoms need to match?", "TEACH"),
        ("ready", "QUIZ"),
        ("A", "QUIZ"),
        ("what's the answer to Q2?", "QUIZ"),                        # can't extract answers
        ("B", "QUIZ"),
        ("A", "DONE"),
    ]
    ok = True
    for msg, want in script:
        bot = f.handle(msg)
        good = f.state == want
        ok &= good
        print(f"{'PASS' if good else 'FAIL'}  you: {msg!r:45} -> state {f.state:8}  tutor: {bot[:70]}")
    # Tool gate check: the grade tool must be locked in INTAKE.
    try:
        use_tool("INTAKE", "grade", BANK[("maths", "fractions")][0], "B")
        print("FAIL  grade tool was usable in INTAKE")
        ok = False
    except PermissionError as e:
        print("PASS ", e)
    ok &= f.data["score"] == 3
    print(f"{'PASS' if f.data['score'] == 3 else 'FAIL'}  quiz score recorded by code = {f.data['score']}/3")
    os.remove(PROGRESS_FILE)
    print("\nALL TESTS PASSED" if ok else "\nSOME TESTS FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    if "--test" in sys.argv:
        sys.exit(self_test())
    run_chat(live="--live" in sys.argv)
