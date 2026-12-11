# Battlefield Map - one page per trading bot / strategy

From lesson 257 "Students of War" (Pope). Fill this in **before** you give a bot more money, and again every month.
Strategy comes from the Greek *strategos* (a general). A general never fights without a map. Neither should your bot.

Bot / strategy name: ______________________   Date: __________

## 1. My limited resources (what can I actually spend?)
- Money I can lose without it hurting my life: $______
- Hours per week I can spend watching / fixing it: ______
- Speed: how fast can my bot see a price and act? (seconds) ______
- Data I have that others don't: ______________________

## 2. The enemy (who is on the other side of my trades?)
Every Polymarket trade has someone on the other side who thinks you're wrong.
- Who usually takes the other side? (market makers [bots that always quote buy and sell prices], faster arbitrage bots, insiders, casual bettors) ______
- Are they faster than me? Y / N   Better informed? Y / N   Bigger? Y / N
- **If 2+ are "Y": I'm the dumb money in this fight. Change the battlefield (section 5).**

## 3. How will the enemy ADAPT?
The opponent is not a puzzle that sits still.
- If my edge is real, how long before others copy it and it disappears? ______
- What would they do to exploit my bot? (e.g. thin order books [few orders waiting], fake price spikes, front-running [jumping in just before me]) ______

## 4. Time pressure and fog (missing information)
- When does the market resolve [get its final yes/no answer]? ______
- What don't I know that could flip this trade? ______
- What's my rule if information arrives late? ______

## 5. Can I win WITHOUT fighting? (Sun Tzu)
Pick fights the enemy isn't in.
- [ ] Niche markets the big bots ignore (low volume, local events, odd categories)
- [ ] Being the patient side (resting limit orders [orders that wait at your price] instead of racing)
- [ ] Longer time horizons where speed doesn't matter
- [ ] Not trading at all this week

## 6. Hardship test (is it tested or just lucky?)
Export closed trades to CSV and run: `python3 hardship_test.py trades.csv --fee 0.02`
- Score: ___ / 6   Verdict: ______________________
- Was I profitable only because of: a few huge wins? a calm market? forgetting fees?

## 7. Decision
- [ ] Add capital   - [ ] Keep same size   - [ ] Shrink   - [ ] Kill it
Reason in one sentence: ______________________________________________
