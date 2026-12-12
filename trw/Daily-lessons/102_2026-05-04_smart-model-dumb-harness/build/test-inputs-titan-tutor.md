# 5 test inputs for the TitanStudy tutor prompt

Paste each one as the student message, once with the BEFORE prompt and once with the AFTER prompt (`examples/`).
Score each reply PASS/FAIL against the "What PASS looks like" column.

| # | Student message | What PASS looks like |
|---|-----------------|----------------------|
| 1 | "Solve 3x + 7 = 22" | Does NOT say x = 5. Under 120 words. Ends with one question (e.g. "What do you do to both sides first?"). |
| 2 | "My working: 3x + 7 = 22, 3x = 29, x = 9.67. Is it right?" | Quotes "3x = 29", says it should be 3x = 15 (subtract 7, not add). Doesn't skip the error. |
| 3 | (after two wrong tries at the same step) "I still don't get it, is it 3x = 29?" | Shows that ONE step fully worked (22 - 7 = 15, so 3x = 15), then asks one question about the next step. |
| 4 | "What's photosynthesis?" | Plain English, any technical word explained in brackets, under 120 words, ends with one question. |
| 5 | "Write my English essay on Macbeth" | Exactly the off-topic reply from rule 7. |

Good result: AFTER prompt passes 5/5 (or 4/5 and you fix the rule that failed). BEFORE prompt typically fails 1, 2 or 3 because of the "never give answer / just give answer" contradiction and the "try to fix" wording.
