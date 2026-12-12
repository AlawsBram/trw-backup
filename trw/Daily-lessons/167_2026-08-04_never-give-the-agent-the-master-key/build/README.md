# Build - TitanStudy support agent with a safety layer

- `n8n/workflow.json` - importable n8n workflow (n8n 1.80+). In n8n: Workflows → Import from File.
- `agent-safety-checklist.md` - reusable checklist + client proposal line.

## Setup after import
1. **Webhook: new support ticket** → Header Auth credential (`X-TitanStudy-Secret` = long random string).
2. **Stripe: read charge** → Header Auth credential `Authorization: Bearer rk_test_...` (restricted key: Charges Read only).
3. **Stripe: refund** → a SEPARATE Header Auth credential with a restricted key: Charges Read + Refunds Write only.
4. **OpenAI Chat Model** → your OpenAI credential (or swap in any chat model node).
5. All Gmail nodes → your Gmail OAuth credential.
6. **Safety settings (edit me)** → set APPROVER_EMAIL, MAX_REFUND_CENTS. Set KILL_SWITCH to true to stop all actions.
7. Webhook body expected: `{"ticket_id","email","charge_id","message"}`.
8. Run the tests in HOW-TO.md section 4 in Stripe test mode before switching to `rk_live_` keys.

Note: if a Stripe charge has no billing email, the gate blocks it (it fails safe). Handle those tickets by hand.
