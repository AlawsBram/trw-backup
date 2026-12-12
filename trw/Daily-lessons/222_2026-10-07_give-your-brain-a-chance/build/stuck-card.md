# The Stuck Card - fill this in BEFORE asking AI or the captains

Copy this into a note each time you're stuck (n8n workflow, trading bot bug, client problem, TitanStudy code). Timer: **10 min** to start; raise it as you get stronger.

```
PROBLEM (one sentence, my own words):

WHAT I KNOW (facts, what works, exact error text):
-

WHAT I DON'T KNOW (the missing pieces):
-

WHERE EXACTLY I'M STUCK (one specific spot, not "it doesn't work"):

WHAT I COULD TRY (1-2 ideas) -> WHAT HAPPENED:
1.
2.

--- only after the timer, if still stuck ---
MY QUESTION FOR AI / CAPTAINS (paste everything above with it):

--- after I get the answer ---
WHY IT WORKS (one line, my own words):
NEXT TIME I SEE THIS I WILL:
```

## Example (made up, just to show how a filled-in card looks)
- **Problem:** My HTTP Request node pulls market data fine, but the next Set node in n8n shows empty fields.
- **Know:** Same URL works in my browser; node shows 200 status (success code); output is one empty item.
- **Don't know:** Whether the data is nested somewhere or the node is parsing it wrong.
- **Stuck where:** Between the HTTP Request node and the Set node - the Set node gets empty fields.
- **Tried:** 1) Opened the JSON view of the HTTP Request output → saw the results sit inside a `data` key. 2) Changed the Set expression to `{{$json.data.markets}}` → works.
- **Why it works:** This API wraps results inside a `data` key, so I have to point at the right level.
- **Next time:** Look at the raw JSON output panel first before blaming the node.

Notice: I never needed AI here - and if I had, my question would have been sharp.

## Weekly check (2 minutes, Sunday)
- How many times this week did I paste a problem into AI within 1 minute? ____
- How many stuck cards did I fill in? ____
- One thing I can now do alone that I couldn't last week: ________
