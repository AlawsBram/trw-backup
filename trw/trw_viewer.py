#!/usr/bin/env python3
"""Mobile-friendly viewer for the TRW course library (~/trw). Token-gated.
Serves: course/module/lesson browsing, inline video, rendered notes.md, snapshot gallery,
transcript, n8n workflow status, and a LIVE call page (auto-refreshing transcript). Read-only."""
import os, json, html, mimetypes, time
from urllib.parse import quote, unquote
from flask import Flask, request, abort, send_file, Response
import markdown as mdlib

BASE = os.path.realpath(os.path.expanduser("~/trw"))
TOKEN = open(os.path.expanduser("~/trw-agent/viewer_token.txt")).read().strip()
app = Flask(__name__)

CSS = """
*{box-sizing:border-box} body{margin:0;background:#0f1216;color:#e7edf3;font:16px/1.5 -apple-system,Segoe UI,Roboto,sans-serif}
a{color:#7cc4ff;text-decoration:none} .wrap{max-width:900px;margin:0 auto;padding:14px}
h1{font-size:20px;margin:8px 0} h2{font-size:17px;margin:18px 0 8px;color:#bcd}
.card{display:block;background:#161b22;border:1px solid #232b36;border-radius:10px;padding:13px 15px;margin:9px 0}
.card:active{background:#1c232d} .muted{color:#8aa0b4;font-size:13px}
.badge{display:inline-block;font-size:11px;padding:2px 7px;border-radius:20px;margin-left:6px;background:#233}
.ok{background:#1f3a24;color:#8be89b} .no{background:#3a1f1f;color:#e89b8b}
.live{background:#3a1f1f;color:#ff6b6b;animation:pulse 1.4s infinite} @keyframes pulse{50%{opacity:.5}}
.crumb{font-size:13px;color:#8aa0b4;margin:6px 0 12px} video{width:100%;border-radius:10px;background:#000}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:8px;margin:10px 0}
.grid img{width:100%;border-radius:8px;border:1px solid #232b36}
.notes{background:#131820;border:1px solid #232b36;border-radius:10px;padding:14px 16px;margin:12px 0}
.notes h1,.notes h2,.notes h3{color:#e7edf3} .notes code{background:#0d1117;padding:1px 5px;border-radius:4px}
.notes pre{background:#0d1117;padding:12px;border-radius:8px;overflow:auto}
details{background:#131820;border:1px solid #232b36;border-radius:10px;padding:10px 14px;margin:12px 0}
summary{cursor:pointer;color:#bcd} .top{position:sticky;top:0;background:#0f1216e0;backdrop-filter:blur(6px);padding:8px 0;border-bottom:1px solid #232b36}
"""

ROOTS = ("AI-Automation", "Sales", "AI-Creative", "AI-Automation-live",
         "Daily-lessons", "Terminator-calls", "Puzzles")

def tok_ok(t):
    if t != TOKEN: abort(404)

def safe(rel):
    rel = unquote(rel or "").strip("/")
    full = os.path.realpath(os.path.join(BASE, rel))
    if full != BASE and not full.startswith(BASE + os.sep):
        abort(404)
    root = rel.split("/")[0] if rel else ""
    if rel and root not in ROOTS:
        abort(404)
    return full, rel

def doc(title, body, head=""):
    return Response(f"<!doctype html><html><head><meta charset=utf-8>"
                    f"<meta name=viewport content='width=device-width,initial-scale=1'>{head}"
                    f"<title>{html.escape(title)}</title><style>{CSS}</style></head>"
                    f"<body><div class=wrap>{body}</div></body></html>", mimetype="text/html")

def page(title, body):
    return doc(title, body)

def link(rel, label, sub="", badges=""):
    href = f"/{TOKEN}/b?p={quote(rel)}"
    s = f"<div class=muted>{html.escape(sub)}</div>" if sub else ""
    return f"<a class=card href='{href}'><b>{html.escape(label)}</b>{badges}{s}</a>"

def is_lesson(full):
    return any(os.path.exists(os.path.join(full, f)) for f in ("meta.json", "video.mp4", "notes.md", "transcript.txt", "audio.mp3", "puzzle.md"))

def lesson_stats(full):
    return (os.path.exists(os.path.join(full, "video.mp4")),
            os.path.exists(os.path.join(full, "notes.md")),
            os.path.isdir(os.path.join(full, "n8n")))

def item_badges(full):
    H = lambda f: os.path.exists(os.path.join(full, f))
    b = ""
    if H("video.mp4"): b += "<span class='badge ok'>video</span>"
    if H("audio.mp3"): b += "<span class='badge ok'>audio</span>"
    if H("transcript.txt"): b += "<span class='badge ok'>transcript</span>"
    elif H("audio.mp3"): b += "<span class='badge no'>transcribing…</span>"
    if H("puzzle.md"): b += "<span class='badge ok'>puzzle</span>"
    if H("application.md") or os.path.isdir(os.path.join(full, "application")): b += "<span class='badge ok'>app</span>"
    if os.path.isdir(os.path.join(full, "n8n")) or H("solution.json") or os.path.isdir(os.path.join(full, "solution")): b += "<span class='badge ok'>build</span>"
    if H("notes.md"): b += "<span class='badge ok'>notes</span>"
    return b

def latest_call():
    best = None
    for rootname in ("AI-Creative", "AI-Automation-live"):
        root = os.path.join(BASE, rootname)
        if not os.path.isdir(root): continue
        for d in os.listdir(root):
            if "live-call" in d and os.path.isdir(os.path.join(root, d)):
                if best is None or d > os.path.basename(best):
                    best = rootname + "/" + d
    return best

def call_title(name):
    try:
        t = open(os.path.join(BASE, name, "title.txt"), encoding="utf-8").read().strip()
        if t: return t
    except Exception: pass
    return os.path.basename(name)

@app.route("/<token>/")
def home(token):
    tok_ok(token)
    body = "<div class=top><h1>📚 TRW — AI Automation library</h1></div>"
    lc = latest_call()
    if lc:
        d = os.path.join(BASE, lc)
        recs = [f for f in os.listdir(d) if f.startswith("recording")]
        newest = max((os.path.getmtime(os.path.join(d, f)) for f in recs), default=0)
        live = newest and (time.time() - newest) < 150
        tag = "<span class='badge live'>● LIVE NOW</span>" if live else "<span class=badge>replay</span>"
        body += f"<a class=card href='/{TOKEN}/live'><b>🔴 {html.escape(call_title(lc))}</b>{tag}<div class=muted>live transcript &amp; recording</div></a>"
    for rootname in ("AI-Automation", "Sales"):
        root = os.path.join(BASE, rootname)
        if not os.path.isdir(root): continue
        body += f"<h2>{html.escape(rootname)}</h2>"
        for c in sorted(os.listdir(root)):
            cp = os.path.join(root, c)
            if not os.path.isdir(cp): continue
            lessons = vids = notes = 0
            for dp, dns, fns in os.walk(cp):
                if is_lesson(dp):
                    lessons += 1
                    v, n, _ = lesson_stats(dp)
                    vids += v; notes += n
            body += link(f"{rootname}/{c}", c, f"{lessons} lessons · {vids} videos · {notes} notes")
    body += "<h2>Chat sections</h2>"
    for rootname, label in (("Daily-lessons", "🪖 Daily New Lessons"),
                            ("Terminator-calls", "🤖 Terminator Calls"),
                            ("Puzzles", "🧩 Puzzles")):
        root = os.path.join(BASE, rootname)
        if not os.path.isdir(root):
            continue
        items = [d for d in os.listdir(root) if os.path.isdir(os.path.join(root, d))]
        n = len(items)
        if rootname == "Puzzles":
            built = sum(1 for d in items if os.path.isdir(os.path.join(root, d, "n8n"))
                        or os.path.exists(os.path.join(root, d, "solution.md"))
                        or os.path.isdir(os.path.join(root, d, "solution")))
            sub = f"{n} puzzles · {built} built"
        else:
            tr = sum(1 for d in items if os.path.exists(os.path.join(root, d, "transcript.txt")))
            sub = f"{n} recordings · {tr} transcribed"
        body += link(rootname, label, sub)
    return page("TRW library", body)

@app.route("/<token>/live")
def live(token):
    tok_ok(token)
    name = latest_call()
    if not name:
        return page("Live call", "<div class=top><h1>🔴 Live call</h1></div><p class=muted>No live call has been captured yet.</p>"
                    f"<a class=card href='/{TOKEN}/'>← home</a>")
    d = os.path.join(BASE, name)
    tp = os.path.join(d, "transcript.txt")
    txt = open(tp, encoding="utf-8").read() if os.path.exists(tp) else ""
    recs = sorted(f for f in os.listdir(d) if f.startswith("recording") and f.endswith((".mp4", ".mkv")))
    newest = max((os.path.getmtime(os.path.join(d, f)) for f in recs), default=0)
    is_live = bool(newest) and (time.time() - newest) < 150
    status = "<span class='badge live'>● LIVE</span>" if is_live else "<span class=badge>ended</span>"
    reclinks = ""
    mp4 = [f for f in recs if f.endswith(".mp4")]
    if mp4:
        src = f"/{TOKEN}/f?p={quote(f'{name}/' + mp4[0])}"
        reclinks += f"<video controls preload=metadata src='{src}'></video>"
    for f in recs:
        rel = f"{name}/{f}"
        reclinks += f"<a class=card href='/{TOKEN}/f?p={quote(rel)}'>⬇ {html.escape(f)}</a>"
    tbody = html.escape(txt) if txt else "waiting for the first 60-second chunk…"
    notes_html = ""
    npath = os.path.join(d, "notes.md")
    if os.path.exists(npath):
        _nmd = mdlib.markdown(open(npath, encoding="utf-8").read(), extensions=["fenced_code", "tables"])
        notes_html = f"<h2>📝 Notes</h2><div class=notes>{_nmd}</div>"
    snaps_html = ""
    sd = os.path.join(d, "snapshots")
    if os.path.isdir(sd):
        imgs = sorted((x for x in os.listdir(sd) if x.endswith(".jpg")), reverse=True)
        if imgs:
            cells = "".join(f"<img loading=lazy src='/{TOKEN}/f?p={quote(name + '/snapshots/' + im)}'>" for im in imgs[:60])
            snaps_html = f"<h2>📸 Screenshots ({len(imgs)})</h2><div class=grid>{cells}</div>"
    body = (f"<div class=top><h1>🔴 {html.escape(call_title(name))} {status}</h1>"
            f"<div class=muted>{html.escape(name)} · <a href='/{TOKEN}/'>home</a></div></div>"
            f"{reclinks}"
            f"{notes_html}"
            f"{snaps_html}"
            f"<h2>Live transcript</h2>"
            f"<div id=tx class=notes style='max-height:70vh;overflow:auto;white-space:pre-wrap'>{tbody}</div>"
            f"<script>var b=document.getElementById('tx');if(b)b.scrollTop=b.scrollHeight;</script>")
    head = "<meta http-equiv=refresh content=15>" if is_live else ""
    return doc("Live call", body, head)

@app.route("/<token>/b")
def browse(token):
    tok_ok(token)
    full, rel = safe(request.args.get("p", ""))
    if not os.path.isdir(full): abort(404)
    crumb = " / ".join(rel.split("/")) if rel else "home"
    top = f"<div class=top><div class=crumb><a href='/{TOKEN}/'>home</a> / {html.escape(crumb)}</div></div>"
    if is_lesson(full):
        return page(os.path.basename(full), top + render_lesson(full, rel))
    body = top
    entries = sorted(os.listdir(full))
    for e in entries:
        ep = os.path.join(full, e)
        if not os.path.isdir(ep): continue
        if is_lesson(ep):
            body += link(f"{rel}/{e}", e, "", item_badges(ep))
        else:
            nsub = sum(1 for x in os.listdir(ep) if os.path.isdir(os.path.join(ep, x)))
            body += link(f"{rel}/{e}", e, f"{nsub} items")
    return page(crumb, body)

def render_lesson(full, rel):
    meta = {}
    mp = os.path.join(full, "meta.json")
    if os.path.exists(mp):
        try: meta = json.load(open(mp))
        except Exception: pass
    title = meta.get("title") or os.path.basename(full)
    out = f"<h1>{html.escape(title)}</h1>"
    if meta.get("player_duration_s"):
        out += f"<div class=muted>{meta['player_duration_s']} s</div>"
    if os.path.exists(os.path.join(full, "video.mp4")):
        src = f"/{TOKEN}/f?p={quote(rel + '/video.mp4')}"
        out += f"<video controls preload=metadata src='{src}'></video>"
    if os.path.exists(os.path.join(full, "audio.mp3")):
        asrc = f"/{TOKEN}/f?p={quote(rel + '/audio.mp3')}"
        out += f"<audio controls preload=metadata src='{asrc}' style='width:100%'></audio>"
    for mdf, icon in (("puzzle.md", "🧩 Puzzle"), ("application.md", "💡 Application"),
                      ("solution.md", "🔧 Solution"), ("README.md", "📄 README")):
        mpath = os.path.join(full, mdf)
        if os.path.exists(mpath):
            _h = mdlib.markdown(open(mpath, encoding="utf-8").read(), extensions=["fenced_code", "tables"])
            out += f"<h2>{icon}</h2><div class=notes>{_h}</div>"
    np = os.path.join(full, "notes.md")
    if os.path.exists(np):
        html_notes = mdlib.markdown(open(np, encoding="utf-8").read(), extensions=["fenced_code", "tables"])
        out += f"<div class=notes>{html_notes}</div>"
    wf = os.path.join(full, "n8n", "workflow.json")
    if os.path.exists(wf):
        dep = meta.get("n8n_workflow_id")
        status = f"deployed (id {dep})" if dep else "draft (not deployed)"
        out += f"<details><summary>⚙️ n8n workflow — {html.escape(status)}</summary><pre>{html.escape(open(wf,encoding='utf-8').read()[:4000])}</pre></details>"
    snap = os.path.join(full, "snapshots")
    if os.path.isdir(snap):
        imgs = sorted(f for f in os.listdir(snap) if f.endswith(".jpg"))
        if imgs:
            out += "<h2>Snapshots</h2><div class=grid>"
            for im in imgs:
                out += f"<img loading=lazy src='/{TOKEN}/f?p={quote(rel + '/snapshots/' + im)}'>"
            out += "</div>"
    imgs = sorted(f for f in os.listdir(full) if f.lower().endswith((".png", ".jpg", ".jpeg", ".gif", ".webp")))
    if imgs:
        out += "<h2>Images</h2><div class=grid>"
        for im in imgs:
            out += f"<img loading=lazy src='/{TOKEN}/f?p={quote(rel + '/' + im)}'>"
        out += "</div>"
    tp = os.path.join(full, "transcript.txt")
    if os.path.exists(tp):
        txt = html.escape(open(tp, encoding="utf-8").read())
        out += f"<details><summary>📝 Transcript</summary><p>{txt}</p></details>"
    return out

@app.route("/<token>/f")
def serve_file(token):
    tok_ok(token)
    full, rel = safe(request.args.get("p", ""))
    if not os.path.isfile(full): abort(404)
    return send_file(full, conditional=True)


@app.route("/<token>/dl")
def download_file(token):
    """Download endpoint for live call notes/pdf/txt/zip."""
    tok_ok(token)
    full, rel = safe(request.args.get("p", ""))
    fname = request.args.get("f", "")
    if not fname or "/" in fname or ".." in fname:
        abort(400)
    target = os.path.join(full, fname)
    if not os.path.isfile(target):
        abort(404)
    return send_file(target, as_attachment=True, download_name=fname)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=int(os.environ.get("PORT", "8866")), threaded=True)
