# Build - lesson 151 "Will SEO crash if I update that website?"

| File | What it is |
|---|---|
| `main.py` | Checker: every URL from the OLD site must still work on the NEW site (status, redirects, title, H1, noindex, canonical). Writes `report.csv`. Exit code 1 = do not publish. |
| `requirements.txt` | Only needs `requests`. |
| `redirects.example.csv` | Format for pages whose address changes (old_path,new_path). |
| `SEO-SAFE-REDESIGN-CHECKLIST.md` | The full investigate → build → check → approve → launch → monitor checklist. |
| `APPROVAL-EMAIL-TEMPLATE.md` | Written-approval email with the "no 100% guarantee" wording from the lesson. |

## Run it
```bash
pip install -r requirements.txt
# before launch: old live site vs staging
python main.py --old https://titanstudy.com/sitemap.xml --new https://staging.titanstudy.com --redirects redirects.csv
# save the old sitemap first so you still have it after launch:
curl -s https://titanstudy.com/sitemap.xml -o old-sitemap.xml
# after launch:
python main.py --old old-sitemap.xml --new https://titanstudy.com --redirects redirects.csv --skip-old
```
Output lines are `PASS` (fine), `CHECK` (changed - decide on purpose) or `FAIL` (would hurt SEO - fix before publishing).

Tested locally with two fake sites: it caught a missing 301 redirect (404), a `noindex` tag, and a planned redirect landing on the wrong page, then went to 0 FAIL once fixed.

Note: if staging is password-protected (basic auth), the script cannot read it; temporarily allow your IP or run it against a preview link.
