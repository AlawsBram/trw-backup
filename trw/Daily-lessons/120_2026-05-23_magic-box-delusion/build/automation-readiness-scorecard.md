# Automation Readiness Scorecard

Score each candidate task 0-2 on each line. Same logic as `index.html`.

| # | Check | 0 | 1 | 2 |
|---|-------|---|---|---|
| 1 | **Written steps** | Nobody can explain it | Explained verbally | Written SOP exists |
| 2 | **Clear rules** | Mostly gut feeling | Some judgement calls | "When X, do Y" all the way |
| 3 | **Clean data** | Scattered / duplicates | Mostly in one place | Single clean source |
| 4 | **Volume** | <20 per week | 20-100 per week | 100+ per week |
| 5 | **Time per item** | <1 min | 1-5 min | 5+ min |
| 6 | **Low damage if wrong** | Costly / public / legal | Annoying but fixable | Harmless, easy to catch |
| 7 | **Data access** | No access possible | Export / manual | API or native n8n node |

**Gate rules (these beat the total):**
- Check 2 (rules) = 0 -> **NOT YET** (you can't prompt Dave's gut feeling).
- Check 1 or 3 = 0 -> **FIX FIRST** (sell the cleanup as Phase 0).
- Check 6 = 0 -> keep a human approval step, or **NOT YET**.

**Total (if gates pass):** 11-14 = **GO** - this is your Phase 1 bottleneck. 7-10 = **FIX FIRST**. 0-6 = **NOT YET**.

Pick the single highest-scoring GO task. Sell that. Nothing else in Phase 1.
