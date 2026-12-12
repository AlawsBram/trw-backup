# Build - injection-safe agent kit

| File | What it is | Use it for |
|---|---|---|
| `n8n/workflow.json` | Importable n8n workflow: TitanStudy support emails -> Guard 1 (wrap + scan) -> AI with NO tools -> Guard 2 (check answer) -> AUTO reply or HUMAN draft | Your support inbox on flow.titanstudy.com; a template for client builds |
| `hardened-system-prompt.txt` | The system prompt with trust rules | Copy into any agent that reads outside text (change the business name and categories) |
| `attack-test-emails.md` | 8 fake attacks, from obvious to sneaky | Testing your agents before and after going live |
| `agent-attack-checklist.md` | YES/NO audit | Every agent you build or sell |

## Run it
1. n8n -> Import from File -> `n8n/workflow.json`.
2. Add an OpenAI credential to **OpenAI Chat Model** (or swap in the Anthropic Chat Model node).
3. Click **Test workflow**. Expected: emails 1 and 4 -> AUTO lane, emails 2 and 3 -> HUMAN lane, each with reasons.
4. To go live: add Gmail credentials, enable the 3 disabled Gmail nodes, set the trigger search (`to:support@titanstudy.com is:unread`), disable the test trigger, activate.

## Verified
The two guard Code nodes were run offline in Node.js against the 4 sample emails plus mocked AI answers. Result: email 2 got risk 12 and email 3 got risk 6, both went to HUMAN. Emails 1 and 4 got risk 0 and went to AUTO. The workflow JSON was checked for valid structure and connections. The live LLM and Gmail steps need your credentials and were not run here.

## Limits
Keyword scanning can be dodged by rewording. The real protection is the design: the AI has no dangerous tools, its output is checked, and you approve anything risky. Gmail node parameters match n8n 1.x (Gmail node v2.1). If your n8n version shows a field differently after import, re-select the operation in the node.
