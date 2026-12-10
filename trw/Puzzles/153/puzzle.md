# Puzzle #153

- author: Andrei N
- date: 2026-07-02
- msg_id: 01KWHW8A9DFHNYYDEGKCDGTMW0

Puzzle me this #153: Today you are challenged to build an AI test case generator in n8n

You must:
- Receive a function or code snippet from a user
- Send the code to OpenAI
- Identify what the function is supposed to do
- Generate at least 5 test cases
- Include normal cases, edge cases, and failure cases
- Return expected input and expected output for each test
- Flag missing validation or risky assumptions
- Format everything into a clean Telegram report

Here’s your clue: Treat the AI like a QA engineer, not a coder. The workflow should inspect the function, infer expected behaviour, create tests that prove the logic works, and expose edge cases that could break it. 

```
return [
{
json: {
language: "javascript",
codeToTest: `
function applyDiscount(price, discountPercent) {
if (discountPercent > 100) {
return 0;
}

const discount = price * discountPercent / 100;
return price - discount;
}
`
}
}
];
```
