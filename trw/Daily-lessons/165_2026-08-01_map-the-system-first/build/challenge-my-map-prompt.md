# "Challenge my map" prompt

Use AFTER you've drawn v1 yourself. Paste into Claude or ChatGPT, attach a photo of your drawing (or paste the text version), and fill in the brackets.

---

```
I've designed a workflow by hand and I want you to CHALLENGE it, not redesign it from scratch.

GOAL (one sentence): [When X happens, I want Y to come out.]
TOOL I'll build it in: [n8n self-hosted / Python script / etc.]

MY MAP (boxes, inputs/outputs, branches, loops):
[paste your text map or describe the attached photo]

Do these things, in this order, and keep each answer short:
1. MISSING CONDITIONS: list every input case my map doesn't handle (missing fields, bad formats, duplicates, API failure, empty AI response). For each, say which box it hits and what branch I should add.
2. FIELDS FROM NOWHERE: list any field used by a box that no earlier box creates.
3. DEAD ENDS: list any branch that has no destination, or any path that never reaches an end box.
4. LOOP CONTROLS: for every loop, check it has (a) a success exit, (b) a confidence/quality exit, and (c) a max-attempts exit. Suggest the numbers.
5. SIMPLIFY: name any boxes that can be merged or deleted without losing anything. Be ruthless.
6. THREE TEST CASES: give me 3 fake inputs (normal, broken, edge case) and say which end box each SHOULD reach on my map.

Rules:
- Don't add new features I didn't ask for.
- Don't rewrite the whole design. Point at specific boxes by name.
- If my map is fine in some area, say "OK" and move on.
```

---

After you get the answer: accept changes that remove holes or remove steps. Be suspicious of changes that only add complexity. Update your drawing to v2, then build.
