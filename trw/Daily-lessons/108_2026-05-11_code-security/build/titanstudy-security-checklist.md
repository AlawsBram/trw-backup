# TitanStudy "Obscurity Is Dead" Security Checklist

Use this before every launch and once a month. Tick each box only when you have **checked it with your own eyes**, not when you *think* it's fine. Lesson rule: **if it isn't locked, assume an AI agent already found it.**

## A. API boundaries (never trust the front end)
- [ ] I have a **list of every API route** (`app/api/**`, `pages/api/**`, Supabase Edge Functions). Run `python3 main.py <repo>` to help find them.
- [ ] Every route is either **locked** (checks the session) or has a `// PUBLIC_ROUTE_OK: <reason>` comment. No route is public "because nobody knows it".
- [ ] Every locked route also checks **ownership** - the student ID comes from the session (`user.id`), never from `?id=` in the URL or the request body.
- [ ] Every response uses an **explicit field list** (`select("display_name, grade_level")`), never `select("*")` or `return user`.
- [ ] **Quiz answers never reach the browser before submit.** The question endpoint returns `id, prompt, options` - not `correct_option` or `explanation`. Marking happens on the server.
- [ ] Supabase **Row Level Security** (database rules that decide which rows each logged-in user can read) is **ON** for every table that has student data, and tested by logging in as a second test student.
- [ ] Admin/tutor pages check a **role** on the server, not just a hidden menu button.
- [ ] **Rate limits** (a cap on how many requests one person can make per minute) exist on login, sign-up and the AI tutor endpoint, so nobody can burn the OpenAI/Claude bill.

## B. Secrets
- [ ] No API keys in code. `git grep -nE "sk-|sk_live|AIza|service_role"` returns nothing real.
- [ ] No private key uses a `NEXT_PUBLIC_` / `VITE_` prefix. The Supabase **service_role** key exists only on the server.
- [ ] `.env*` is in `.gitignore`, and `git log --all -- .env` shows it was **never** committed.
- [ ] Any key that was **ever** exposed has been **rotated** (new key made, old key deleted) - not just removed from the code.
- [ ] Open titanstudy.com in Chrome → DevTools (F12) → **Sources** → search (Ctrl+Shift+F) for `sk-`, `key`, `secret`. Nothing real shows up.

## C. AI tutor prompts
- [ ] The system prompt contains **no secrets, no admin URLs, no other students' data** - assume a student will get the bot to print its prompt.
- [ ] The tutor only receives the **current student's** data, fetched by the server, never a whole class list.

## D. n8n (flow.titanstudy.com)
- [ ] Every **Webhook** node has **Authentication = Header Auth** (or Basic Auth) with a long random value. A random path is not a lock.
- [ ] Keys live in **n8n Credentials**, not pasted into HTTP Request node fields.
- [ ] n8n editor is behind a login with a strong password + 2FA, and n8n is **updated** (old self-hosted n8n versions have had public security holes).
- [ ] Exported workflow `.json` files in Git were scanned with `python3 main.py`.

## E. Dependencies
- [ ] `npm audit --audit-level=high` shows **0 high / 0 critical**.
- [ ] Dependabot is on (`.github/dependabot.yml`) and its PRs get merged weekly.
- [ ] Next.js, Supabase JS and n8n are on a version released in the last few months.

## F. Fight AI with AI (the pipeline)
- [ ] `.github/workflows/security-scan.yml` runs on every push (Gitleaks + npm audit + paranoid-scan).
- [ ] The deploy (Vercel / server) only goes out from a branch whose scan is **green**.
- [ ] Once a month: paste one risky route into Claude/ChatGPT with the prompt in `ai-review-prompt.md` and fix what it finds.
