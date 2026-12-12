# Code Security - Guidance Professor (notes)

## The one idea
**"Nobody will find it" is no longer a security plan: AI agents now scan everything, so anything you hide instead of lock will be found.** Real protection is two things - **a backend that trusts nothing and sends only what is needed**, and **an automatic scanner that checks every push before it goes live**.

## Pointers
- The old checklist - **login screen, hashed passwords** (passwords scrambled one-way so a stolen database doesn't show them), dashboard behind login - was "secure" five years ago. Today it is **the front door left open**.
- **Security by obscurity** (hoping a hole stays safe because nobody knows it exists) is the habit the lesson attacks. Examples it names:
  - a **"secret" internal API route** (a web address your app's code calls to get or change data) that has no lock because "nobody knows about it";
  - **outdated npm packages** (code libraries your project borrows) left for months **because the app still compiles**;
  - sending the **whole user object** (the full database row, including hidden/sensitive fields) to the browser and using **React to hide** the fields the user shouldn't see. The data is still sitting in the browser - anyone can open DevTools and read it.
- Why it used to "work": **a human hacker didn't have time** to look that closely. That excuse is gone.
- The lesson's evidence: security-focused AI models (it names **Claude Mythos** and **GPT-5.4 Cyber**) were pointed at **OpenBSD** - one of the most hardened operating systems on Earth - and found **zero-day vulnerabilities** (holes nobody knew about, so no fix exists yet) that had sat there for **27 years**.
- Logic: if AI finds holes that experts missed for 25+ years in peer-reviewed code, **your hobby Next.js app has no chance by hiding**.
- What an attacker's **autonomous agent** (an AI that works on its own without a human clicking) does to your domain, in seconds:
  1. **maps every exposed API route**,
  2. **cross-checks every package you use against known-exploit databases**,
  3. **reads your unminified front-end code** (the readable JavaScript sent to every visitor) and pulls out **hard-coded API keys**.
- **Amateurs hope nobody looks. Operators build with paranoia.**
- **Shift 1 - Be paranoid about API boundaries** (the line where your server hands data to the outside world):
  - **Never trust the front end.** Anything in the browser can be read or changed by the user.
  - Return **only the fields asked for** - profile request gets e.g. 3 fields, not the whole row.
  - **Default = locked.** If an endpoint doesn't *explicitly* need public access, it goes behind **strict authorization** (checking not just "are you logged in?" but "are you allowed to see *this exact thing*?").
- **Shift 2 - Fight AI with AI.** You can't hand-read every line any more. Put **automated security scanning in your deployment pipeline** (the automatic steps that run when you push code): every push → scan dependencies, check routes, flag exploits **before it touches the live server**.
- Closing line: **"Obscurity is dead."** If there's a hole, an AI will find it - build boundaries that **hold up under a microscope**.
- Honest note: the transcript is short (about 2.5 minutes). It gives the mindset and two rules, not tool names - the specific tools in the HOW-TO are my picks, not the lesson's.

## Explained like you're 15
Think of your app as a **school building**. The old idea of security was: put a lock on the front door (login), and keep the staff room key in a drawer nobody knows about (a "secret" API route). For years that sort of worked, because a burglar had to walk round the whole building by hand, and most couldn't be bothered.

Now imagine every burglar has a **swarm of drones** that flies round the building in seconds, photographs every window, tries every door handle, and checks every lock model against a list of locks known to be pickable. The "secret" side door? Found instantly. The cheap old lock you never replaced because "it still closes"? That's your outdated npm package - on the list. The spare key taped under the doormat? That's the API key you hard-coded into front-end code.

And the worst habit: handing every visitor a **folder with everyone's exam grades in it**, but with a sticky note over the private bits saying "please don't peek". That is what sending the whole user object and hiding fields with React is. The sticky note is not a lock - anyone can lift it.

So the lesson's fix has two parts. First, **the receptionist (your backend) hands out only the one sheet you asked for**, and every door that isn't meant to be public is locked *and* checks your ID for that specific room. Second, **get your own drone swarm** - an automatic scanner that inspects the building every time you change anything, so you find the open window before the burglars do.

## The things to hunt
1. **Unlocked "hidden" routes** - any API route or webhook (a URL another app calls to trigger something) with no login/authorization check, that you assumed nobody would find.
2. **Over-sharing responses** - any endpoint that returns a whole database row (`select *`, `return user`) instead of a short list of named fields; especially anything the front end then hides with CSS/React.
3. **Login-but-no-ownership checks** - routes that check "logged in?" but not "is this *your* record?" (change the ID in the URL and you see someone else's data).
4. **Secrets in front-end code** - API keys in browser JavaScript, `NEXT_PUBLIC_` variables holding private keys, keys committed to Git.
5. **Old dependencies** - packages untouched for months; run `npm audit` / `pip-audit` and fix highs and criticals.
6. **No scanner on push** - if nothing automatic checks your code before it deploys, set one up (GitHub Actions with a secret scanner + dependency audit).
