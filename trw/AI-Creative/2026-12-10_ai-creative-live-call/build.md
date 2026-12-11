# Build — AI-Creative Live Call (2026-12-10)

## Status: nothing to build for this lesson

This recording (~7.6 min) is a **concept lesson with slides only**. No tool, platform, n8n
workflow, code or automation is opened or configured. Every frame is a "LEAD GENERATION"
diagram, and the last slide is a self-check quiz. So there is no workflow to copy. This
file instead records the exact diagram shown, so it can be redrawn or used as the plan
for later builds.

> Note: no `snapshots/` folder came with this lesson. The frames used for this
> write-up were taken straight from `recording.mkv`, one every ~38 s.

## Diagram 1 — The "map" segment in focus (opening slides)

```
        ┌──────────────┐
   ┌──▶ │   PROSPECT   │ ──┐
   │    └──────────────┘   │
   │    ┌──────────────┐   │
   └─── │   OUTBOUND   │ ◀─┘      (the business owner keeps cycling: outbound → prospect)
        └──────────────┘
                │
                ▼
        ┌──────────────┐
        │  ATTENTION   │
        └──────────────┘
                │
                ▼
        ┌──────────────┐
        │    LEADS     │
        └──────────────┘
```

## Diagram 2 — Side-by-side comparison (main part of the lesson)

```
 [HEALTH] [WEALTH] [RELATIONSHIPS]          [HEALTH] [WEALTH] [RELATIONSHIPS]
        \     |     /                              \     |     /
         ▼    ▼    ▼                                ▼    ▼    ▼
        ┌──────────┐                           ┌───────────────────┐
     ┌─▶│ PROSPECT │─┐                      ┌─▶│ QUALIFIED PROSPECT │─┐
     │  └──────────┘ │                      │  └───────────────────┘ │
     └──│ OUTBOUND │◀┘                      └──│     OUTBOUND       │◀┘
              │                                         │
         ATTENTION                                 ATTENTION
              │                                         │
            LEADS                                     LEADS

   LEFT: the usual model                  RIGHT: the campus model
   (spray-and-pray, or avatar/ICP         (prospect is "qualified" = has a
    paralysis)                             HIGHER PROBABILITY OF REPLYING)
```

- The three top boxes are the **markets** (Health, Wealth, Relationships). The student
  picks **one** of them.
- The only change between left and right is **Prospect → Qualified Prospect**.

## Diagram 3 — Closing self-check (final slide)

1. What are the two outbound channels?
2. What are the two types of traffic?
3. What is the difference between a lead and a prospect?
4. How many markets are there and how many did you choose?
5. What is our definition of a qualified prospect? (not the textbook or guru version)

## How the idea becomes a later build (pseudocode, NOT shown in the video)

The professor says the next lessons will cover *which signals show that a reply is
likely* and *how to get qualified prospects with AI at scale*. The logic, in short:

```
market = choose_one(["health", "wealth", "relationships"])
prospects = source_prospects(market)                 # bulk, no avatar building
for p in prospects:
    p.reply_probability = estimate_reply_signals(p)  # signals taught in upcoming lessons
qualified = [p for p in prospects if p.reply_probability >= threshold]
for p in qualified:
    send_outbound(p)                                 # AI-assisted mass outreach
leads = [p for p in qualified if p.replied_with_interest]
```

Treat this as a placeholder plan. Rebuild it properly once the lessons that teach the
signals and tools are released.
