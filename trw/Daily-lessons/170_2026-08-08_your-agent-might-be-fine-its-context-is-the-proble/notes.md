# Your Agent Might Be Fine. Its Context Is the Problem. - TRW AI-Automation campus (Daily lesson, 2026-08-08) (notes)

## The one idea
**When an agent performs badly, check what you are feeding it before you blame the model. Less context, but the right context, often beats more context and a smarter model.**

## Pointers
- **Context** is *everything the model can see when it makes a decision*, not just your prompt. That includes:
  - the **system instructions** (the permanent "who you are and how you behave" text),
  - the **tool descriptions** (the short text that tells the agent what each tool does),
  - **previous messages** (chat history),
  - **memory** (facts saved from earlier chats),
  - **retrieved documents** from **RAG** (Retrieval-Augmented Generation: the system looks up documents and pastes them in),
  - **database results**, **MCP tools** (Model Context Protocol: a standard way to plug extra tools into an agent), and **guardrails** (safety rules).
- The common mistake, made even by the lesson's author: thinking **more context = a smarter agent**. With today's models, **extra information can make them perform worse.**
- The study quoted in the lesson, on long-running agents:
  - keeping the **full conversation history** gave about **71% task completion**;
  - **pruning** (cutting out) old tool interactions **raised** the score;
  - pruning **plus summarization** (swapping old messages for a short summary) gave **over 91%**.
  - So: **less context, better results.**
- Where this noise usually comes from:
  - **massive prompts** stuffed with every rule, example and edge case;
  - a **RAG** setup that pulls in **20 documents** "in case one of them has the answer";
  - an agent with **lots of tools** whose descriptions are **unclear or overlap**.
  - Each one makes the model **search through noise every time it thinks.**
- **Before swapping models** (GPT to Claude, Claude to Gemini), **inspect the context** first.
- Five questions to ask about the context:
  1. Which **instructions** does it need *right now*?
  2. Which **tools** does it need for *this specific step*?
  3. Which **memories** are actually relevant?
  4. What **data** should be retrieved?
  5. What can **safely be removed**?
- Build a **context preflight**: a check you run before important decisions. It makes sure the agent gets **the smallest amount of high-quality information** it needs to do the job.
- **Agency angle:** **audit client systems' context** regularly: prompt size, number of tools, number of memories, how messy the RAG knowledge base is.
  - This is **ongoing work**, which is a natural reason for a **retainer** (a monthly fee to keep looking after a system).
  - Over time, **cleaning and optimizing context matters as much as maintaining the workflow itself.**
- Recap: smarter models help and the right tools help, but **the model can only work with what you put in front of it.**

> Honest note: the transcript is short (about 3 minutes). It does not name the study or the author, so the 71% and 91% figures are quoted as the lesson gives them.

## Explained like you're 15
Picture a really good student sitting an exam. They are smart, but you hand them the question paper with **every textbook they own** stapled to it: last year's notes, three old mock papers, a dictionary and a pile of rules ("write in blue pen", "don't write in margins", "show working, but not too much working"...). The answer is somewhere in that pile, but they spend the whole exam flipping pages. Their grade drops. They are not dumb. They are buried.

An AI agent works the same way. Everything you give it (the system prompt, the chat history, the tool list, the documents your search pulled in) lands on its desk at once, every single time it has to think. When it gets answers wrong, people's first move is to "hire a smarter student", meaning they switch to a more expensive model. But a smarter student buried under the same pile still flips pages.

The fix is to **clear the desk before the exam**. Give the student only the question, the one formula sheet for *this* topic, and a short note of what they already solved ("Q1-3 done, answer to Q2 was 14"), instead of every scrap of their working. That short note is **summarization**. Throwing away old scrap paper is **pruning**. In the study, doing both raised the score from about 71% to over 91%, with the same student.

And if you run a tutoring service that looks after other people's students (an AI agency looking after clients' agents), clearing those desks is a job you can charge for every month, because the piles keep growing back.

## The things to hunt
1. **The giant system prompt.** Is it full of rules for situations that never come up in this step? Duplicate or contradicting rules? Twenty examples where two would do?
2. **Unbounded chat history.** Is the full conversation (including old tool calls and their raw outputs) sent every turn? Cap it, prune old tool results, and summarize the rest.
3. **Over-fetching retrieval.** Is your RAG pulling 10 to 20 chunks "just in case"? Drop it to the top 3 to 5 and check whether answers get *better*.
4. **Tool overload.** Count the tools the agent can see. Are any unused, overlapping ("search_docs" vs "lookup_docs") or badly described? Only expose the tools this step needs.
5. **Irrelevant memory.** Are stored memories being injected whether or not they matter to the current question?
6. **"Swap the model" reflex.** Before upgrading the model, run a context preflight and fix the noise first, then re-test.
7. **Client retainer check.** For every client agent you built, audit its context every month: prompt length, tool count, memory count, knowledge-base mess.
