# HOW-TO - Lock down your app before an AI finds the holes
Applying Code Security to TitanStudy (titanstudy.com), plus the n8n webhooks on flow.titanstudy.com that feed it.

> Note: I'm assuming TitanStudy runs on **Next.js + Supabase** (the most common setup for this kind of site, and the lesson itself talks about Next.js and React). If yours uses something else, the ideas are the same - only the file names change.

## 1. What problem this solves
**Are you facing this?** TitanStudy has a login page, so it *feels* safe. But somewhere there's an `/api/profile?id=...` route that sends back a student's whole row - email, parent's phone, Stripe customer ID - and the React page simply doesn't show those fields. The quiz page loads the questions **with the correct answers included** and only reveals them after submit. There's an OpenAI key sitting in a file "temporarily". An n8n webhook at `flow.titanstudy.com/webhook/new-signup` accepts anything anyone POSTs to it. Your `package.json` hasn't been updated since you built the site. None of this has caused trouble *yet*, so it feels fine.

The lesson's point: "yet" is only because nobody looked. An AI agent can map every route, read every JS file and check every package in seconds. A smart student could open DevTools (the browser's built-in inspector, F12) and read every quiz answer today.

**This IS the fix when:** you have a real website, API or automation that handles other people's data, money or paid AI calls, and you've been relying on "nobody knows that URL" or "the page hides it".
**This is NOT the fix when:** the problem is a weak password, a phished account, or a server that's been hacked at the OS level - those need 2FA, password managers and server hardening, which this lesson doesn't cover. It's also not a replacement for a professional pentest (a paid expert attack test) if you're storing payment card data or lots of children's data at scale.

## 2. Before you start
All free. **No money, no API key, no server needed** for the scan itself.
- **Python 3.8+** to run the scanner in `build/main.py` - https://www.python.org/downloads/ (already on most Macs/Linux).
- **Node.js + npm** (you already have it if you build TitanStudy) for `npm audit` - https://nodejs.org
- **A GitHub account** with TitanStudy's code in a repo - https://github.com (GitHub Actions is free for public repos and has free minutes for private ones).
- **Gitleaks** (finds secrets in Git history; runs inside GitHub Actions, nothing to install) - https://github.com/gitleaks/gitleaks
- **Dependabot** (built into GitHub, opens update PRs) - https://docs.github.com/en/code-security/dependabot
- Optional: **Claude** (https://claude.ai) or ChatGPT for the "fight AI with AI" review using `build/ai-review-prompt.md`.
- Access to your **n8n editor** at flow.titanstudy.com.

## 3. Step-by-step
1. **Make the route list.** Run `python3 build/main.py /path/to/titanstudy`. Its OPEN-ROUTE lines plus your own look through `app/api/` give you every door into your site. Write them in a list.
2. **Default = locked.** For each route ask "does a logged-out stranger truly need this?" If no, add a session check at the top (`supabase.auth.getUser()` → if no user, return 401 [the "you're not logged in" code]). If yes, add `// PUBLIC_ROUTE_OK: <reason>` so being public is a decision, not an accident.
3. **Add ownership.** Anywhere a route takes an ID from the URL or body, replace it with `user.id` from the session - or check that the requested record belongs to that user. Turn on **Row Level Security** (Supabase's per-row rules) for every table with student data.
4. **Cut every response down to named fields.** Replace `select("*")` and `return NextResponse.json(user)` with a list of exactly what that screen shows. For quizzes: send `id, prompt, options` only. Mark answers on the server in a `/api/quiz/submit` route.
5. **Hunt secrets.** Fix every SECRET and PUBLIC-ENV line from the scan. Move keys to your host's environment variables (Vercel → Project → Settings → Environment Variables), never with a `NEXT_PUBLIC_` prefix. Then **rotate** each one that was ever in code (create new key, delete old) - assume it's stolen.
6. **Lock n8n.** Open each workflow with a **Webhook** node → set **Authentication: Header Auth** → create a Header Auth credential (name `X-Titan-Token`, value a 40+ character random string) → send that header from TitanStudy's server. Move any pasted keys into **n8n Credentials**. Update n8n to the latest version.
7. **Update packages.** Run `npm audit`, then `npm audit fix`, then retest the site. For anything left "high" or "critical", update that package by hand (`npm install package@latest`).
8. **Put the scanner on every push ("fight AI with AI").** Copy `build/main.py` → `scripts/paranoid_scan.py`, `build/github-actions/security-scan.yml` → `.github/workflows/`, `build/github-actions/dependabot.yml` → `.github/`. Commit and push. From now on every push runs Gitleaks + npm audit + paranoid-scan and goes red if something HIGH appears.
9. **Monthly AI review.** Pick your riskiest route (payments, AI tutor, admin) and run it through `build/ai-review-prompt.md`. Then tick through `build/titanstudy-security-checklist.md`.

## 4. Testing
- **Scanner:** `python3 scripts/paranoid_scan.py . --fail-on high; echo $?` → good output is `HIGH 0` and exit code `0`. (Try it on `build/example-bad-app` first: you should see 5 HIGH, 2 MEDIUM - that proves it works.)
- **Pipeline:** on GitHub → **Actions** tab → the `security-scan` run is green. To prove it bites, push a branch with a fake line `const k = "sk_live_` + 24 random letters + `"` - it should go red. Delete the branch after.
- **Logged-out test:** open a private/incognito window and visit `https://titanstudy.com/api/profile` → you should get `401`, not data.
- **Two-student test:** log in as test student A, copy a request from DevTools → Network, change the ID to test student B's → you should get `401`/`404`, never B's data.
- **Quiz test:** load a quiz, open DevTools → Network → click the questions request → the response must contain **no** `correct` / `answer` / `explanation` fields.
- **n8n test:** `curl -X POST https://flow.titanstudy.com/webhook/new-signup -d '{}'` without the header → should return `403`/`401`, not run the workflow.
- **Mindset check (the question to ask yourself):** *"If a stranger had a robot that read every file and tried every URL on my site, what would it get?"* If the honest answer is "nothing it shouldn't," you did it right.

## 5. How this exact example was applied
Working files are in `build/example-bad-app/` (before) and `build/example-fixed-app/` (after) - fake keys only.

**Before** - `app/api/profile/route.ts`:
```ts
export async function GET(req: Request) {
  const id = new URL(req.url).searchParams.get("id");
  const { data: user } = await supabase.from("students").select("*").eq("id", id).single();
  return NextResponse.json(user); // React hides email, parent_phone, stripe_customer_id...
}
```
Plus `lib/tutor.ts` with `const OPENAI_KEY = "sk-proj-..."` and `process.env.NEXT_PUBLIC_SUPABASE_SERVICE_ROLE_KEY`, plus an n8n export where the **Webhook** node (path `titan-signup-8f2k`) had no authentication and an **HTTP Request** node had a Telegram bot token pasted into its URL.

`python3 build/main.py build/example-bad-app` → **HIGH 5, MEDIUM 2**: open route, secret OpenAI key, service-role key in `NEXT_PUBLIC_`, open n8n webhook, Telegram token in a node, plus two over-sharing warnings. Notice it did **not** flag `app/api/quiz/route.ts`, which already checks `supabase.auth.getUser()` and selects only `id, prompt, options`.

**After** - `app/api/profile/route.ts`:
```ts
export async function GET() {
  const supabase = createClient();                       // anon key + user's cookie
  const { data: { user } } = await supabase.auth.getUser();
  if (!user) return NextResponse.json({ error: "unauthorized" }, { status: 401 });
  const { data } = await supabase
    .from("students")
    .select("display_name, grade_level, avatar_url")     // exactly 3 fields
    .eq("id", user.id)                                   // ID from session, not the URL
    .single();
  return NextResponse.json(data);
}
```
The OpenAI key moved to a server-only env var (`OPENAI_API_KEY`, `import "server-only"`), the service-role key lost its `NEXT_PUBLIC_` prefix, the n8n Webhook node got **Authentication → Header Auth**, and the Telegram token moved into an n8n **Telegram API credential** used by the **Telegram** node. Re-scan → **HIGH 0, MEDIUM 0**. The whole thing is now guarded by `.github/workflows/security-scan.yml` on every push.

## 6. How YOU would apply it
1. Which TitanStudy API routes have I never actually tried to call while logged out?
2. Is there any screen where the browser receives data that the page then hides - quiz answers, other students' scores, emails, prices, admin flags?
3. If I `git log --all -p | grep -E "sk-|sk_live|AIza"` right now, what comes back - and have I rotated those keys?
4. Which n8n webhooks on flow.titanstudy.com would run if a stranger POSTed to them - and what would that cost me (AI calls, emails, Telegram spam)?
5. Does *anything* automatic stop bad code reaching the live site, or is it just me remembering to be careful?

**When this is the wrong tool:** Don't spend days hardening a throwaway prototype on localhost that holds no real users, no real keys and no money - ship it, and apply this before the first real user signs up. Don't treat paranoid-scan going green as "secure" - it's a smoke alarm, not a security audit, and it can't catch every logic bug. And don't use this lesson for account takeover via phishing or weak passwords - that's 2FA and password managers, a different fix.

## 7. When you want to... make sure nobody can sneak data out of your website
1. **Step 1:** Write down every web address your site's code talks to behind the scenes.
2. **Step 2:** For each one, make it check "who are you?" first - unless it truly has to be open to everyone.
3. **Step 3:** Make it also check "is this *your* stuff?" so one student can never see another's.
4. **Step 4:** Make it hand back only the few bits the page needs - never the whole record with a "please don't look" note on it. Never send quiz answers before the student submits.
5. **Step 5:** Take every password-like key out of your code, keep it on the server, and swap it for a fresh one.
6. **Step 6:** Put a lock (a secret header) on every n8n web address that starts a workflow.
7. **Step 7:** Update your old code libraries.
8. **Step 8:** Set up a robot (GitHub Actions) that checks all of the above every time you change the code, and stops you if something's wrong.
9. **Step 9:** Once a month, ask yourself: "If a robot tried every door on my site, what would it get?" - and go check.
