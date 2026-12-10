# Puzzle #197

- author: Andrei N
- date: 2026-09-27
- msg_id: 01M3H5MYTSCZ9C6MJK1BA2HMNX

Puzzle me this #197: Today you are challenged to build a Visual Rules Engine for an e-commerce store. Your goal is to let a business create complex rules visually instead of hard-coding them into the application.

You must:
- Build a drag-and-drop visual rule builder
- Let users create multiple rules
- Support conditions using AND / OR logic
- Allow conditions such as cart value, customer type, product category, quantity, country, stock level, and discount code
- Support operators such as equals, does not equal, greater than, less than, contains, and between
- Allow conditions to be nested into groups
- Let each rule trigger one or more actions
- Support actions such as apply discount, give free delivery, show a message, add a free product, or block checkout
- Allow rules to be enabled and disabled
- Add rule priority so conflicting rules execute in the correct order
- Build the actual rule evaluation algorithm in code
- Create a Test Rule mode
- Let the user enter fake cart and customer data
- Run that data through the rules engine
- Visually show which conditions passed and failed
- Show exactly which actions were triggered
- Detect conflicting rules
- Save and reload rule configurations
- Export and import rules as JSON
- Add a human-readable explanation such as:
"If the customer is VIP AND the cart is over £100, give 15% off and free delivery."

BONUS:
- Build a node-based mode where conditions can be connected visually
- Add version history with the ability to restore an older rule set
- Create a simulation that runs 100 fake orders through the engine and reports how often each rule triggers

Here's your clue: The UI is only the editor. The important part is the engine underneath it. A rule should be stored as structured data that your code can evaluate against ANY order. If your discount only works because you buried `if (cart > 100)` inside a React button, you've built a form with delusions of grandeur.

