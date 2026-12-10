# Puzzle #197 — Visual Rules Engine for e-commerce ("RuleCart")

**Status: DONE.** All required features and all 3 bonuses are built. 15 node tests pass (`node --test solution/tests/engine.test.js`). A headless Chromium run (`tests/headless_check.py`) drives the app through drag and drop, node wiring, test mode, simulation, conflicts, history, import/export and a reload, with 0 JS errors.

## Run it
- Open `solution/index.html` in a browser. It works from `file://`, with no build step and no libraries.
- Tests: `node --test solution/tests/engine.test.js`
- Headless check: `PLAYWRIGHT_BROWSERS_PATH=/root/trw-agent/.pw python3 solution/tests/headless_check.py`
- A demo set of 12 rules loads on first open, together with a "VIP laptop order" test cart.

## Files
| File | What it is |
|---|---|
| `solution/engine.js` | **The engine.** Schema (fields, operators, actions), evaluation with a full trace, priority and conflict resolution, English explanations, validation, import/export, a satisfiability-based conflict detector, a random order generator and the simulation. It is a pure UMD module with no DOM, so the browser and the node tests run the same code. |
| `solution/samples.js` | 18-product catalog, 12 demo rules, 5 preset test orders |
| `solution/app.js` | State, undo/redo, localStorage, the block builder (HTML5 drag and drop), rules table, test panel, import/export |
| `solution/nodes.js` | Node mode (bonus): the same rule drawn as a graph with draggable nodes and wires |
| `solution/views.js` | Simulation (bonus), Conflicts, Version history (bonus), Settings |
| `solution/tests/` | `engine.test.js` (15 tests), `headless_check.py` |
| `solution/screenshot-*.png` | builder with test trace, nodes, simulation, conflicts, history, mobile |

## Answer to the clue: a rule is data
```json
{ "name": "VIP Discount", "enabled": true, "priority": 1, "stopProcessing": false,
  "conditions": { "type": "group", "logic": "AND", "negate": false, "children": [
    { "type": "condition", "field": "cartValue", "op": "gt", "value": 100 },
    { "type": "condition", "field": "customerType", "op": "eq", "value": "VIP" },
    { "type": "group", "logic": "OR", "children": [
      { "type": "condition", "field": "productCategory", "op": "eq", "value": "Electronics" },
      { "type": "condition", "field": "productCategory", "op": "eq", "value": "Laptops" } ] } ] },
  "actions": [ { "type": "discount", "params": { "kind": "percent", "value": 15 } },
               { "type": "freeDelivery" }, { "type": "message", "params": { "text": "Thanks for being a VIP!" } } ] }
```
No UI code contains business logic. Both editors (blocks and nodes) only edit this JSON, and `RuleEngine.run(rules, order, settings)` evaluates it against any order.

## Requirement → where
| Requirement | How |
|---|---|
| Drag-and-drop builder | Drag palette items into any group (including nested ones) or into THEN. A blue line shows where the item will land. Drag ⋮⋮ to move a condition or group between groups, or to reorder actions. Clicking a palette item adds it to the IF block. |
| Multiple rules | Rules table: select, create, duplicate and delete. The sidebar filters by type (Discounts, Shipping, Products, Messages, Restrictions) with counts, and there is a search box. |
| AND / OR, nested groups | Each group has an AND/OR selector and a **NOT** toggle. Groups nest to any depth. |
| Fields | cart value, product category, product, quantity, customer type, country, discount code, stock level |
| Operators | equals, does not equal, greater than, at least, less than, at most, between, not between, contains, does not contain, is one of, is not one of. Each field only offers the operators that suit its type. |
| Multi-item fields | Category, product and stock level have an **any item / every item** selector. Negative operators default to "every", so "category does not equal Batteries" means *no* battery is in the cart. |
| Multiple actions | apply discount (percent or fixed, whole cart or one category), free delivery, set shipping method, add free product, show message, block checkout |
| Enable/disable | Toggle in the table and in the rule header. Disabled rules are not run. |
| Priority | A lower number runs first. Edit the number, use ↑/↓, or drag rows (priorities are then renumbered). There is also a **Stop processing lower rules** option per rule. |
| Rule evaluation algorithm | `engine.js` → `evalNode` (recursive, no short-circuit, so every condition appears in the trace) and `run()` |
| Test mode, fake data | Right panel. Order Data has products with qty, price and stock. Customer Data has type and country. Also discount code, 5 presets and 🎲 random order. You can test **all enabled rules** or **this rule only**. |
| Show pass/fail | The results show each rule's condition tree with ✓/✗ and the actual value ("actual: Laptops (MacBook Pro 14")"). **Test Rule** also outlines every condition, group and action in the builder in green or red. |
| Which actions fired | Each action shows **applied / overridden / duplicate / skipped**, with the reason. Totals cover subtotal, discount, shipping method and cost, and the total. Messages, free items and a block banner are shown too. |
| Detect conflicts | See below. The Conflicts tab has a badge count. Conflicts resolved at run time also appear in each test result. |
| Save/reload | Every change is autosaved to localStorage. **Save** (Ctrl+S) creates a named version. Undo/redo work with Ctrl+Z / Ctrl+Y. |
| Export/import JSON | `rulecart/v1` format, with settings included. Import runs `importRuleSet`, which validates every field, operator and action and refuses the whole file on any error, listing the reasons. |
| Human-readable explanation | `explainRule()`, for example: *"If the cart value is greater than £100 AND the customer type is VIP AND (the cart has a product whose category is Electronics OR the cart has a product whose category is Laptops), then give 15% off, give free delivery and show the message “…”."* NOT groups read as "it is NOT true that (…)". |
| **Bonus: node mode** | Conditions, groups, IF, THEN and actions are nodes. Drag a node's output ● onto a group's input ● to re-parent it in the JSON (loops are refused). Click a wire to disconnect a node. Disconnected nodes are drawn dashed and the engine ignores them (validation warns). Click a group's title to flip AND/OR. Positions are saved. Test results colour the nodes and wires. |
| **Bonus: version history** | Snapshot list with a Compare view (rules added, removed and changed). Restore saves the current state first and can be undone. |
| **Bonus: simulation** | 100 (up to 20,000) seeded random orders go through the real engine. It reports orders with ≥1 rule, orders with a conflict, no-match orders, blocked checkouts, average discount and revenue impact, plus per-rule trigger bars with the overridden share hatched. Every simulated order has a **Test** button that loads it into the test panel. |

## Conflict resolution (runtime)
- **Discounts:** a Settings policy decides. **priority** means the first matching rule's discounts win and the rest are marked overridden. **best** means the biggest saving wins. **stack** applies discounts one after another. A global max-discount % cap applies in every mode.
- **Shipping method:** the first rule wins and later different methods are overridden. **Free products:** each product is added once. **Block:** the first block wins. **stopProcessing:** lower rules are listed as skipped.

## Conflict detection (static)
`analyze()` turns each rule's conditions into DNF, pushing NOT down with De Morgan and flipping each operator and any/every. It then checks each AND-term per field:
- numbers: intersection of interval unions, with open/closed ends, ≥0, and integer-only fields such as quantity
- strings: eq/in candidate sets, closed domains (customer type), contains/not-contains
- multi-item fields: each "any" condition must be satisfiable together with all the "every" conditions

Two rules **conflict** if their actions clash (two discounts, different shipping methods, a block plus a benefit, the same gift, a stop rule) **and** some order can satisfy both. It also reports rules that can never fire (e.g. `cart > 500 AND cart < 200`), invalid values, identical conditions and priority ties. A search over 1,500 random orders finds an **example order** for each conflict, with a "Load into Test" button. Example: VIP Discount and SUMMER20 overlap, and the VIP 15% overrides the 20% under the priority policy. Wholesale Express and Heavy Goods Freight never overlap, because Express requires NOT Furniture.

## Notes and limits
- The analyzer treats fields as independent: it doesn't know that cart value is the sum of item prices. It can therefore call an overlap "proven" when no real cart has it. In that case no example order is found, and the card says so.
- Everything is stored in the browser (localStorage); there is no server.
