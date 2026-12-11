"""Sensitive-information detection.

Three independent layers, merged per character span:

1. CODE  - deterministic patterns with validators (IBAN mod-97, Luhn, NI
           prefixes, date parsing) and label context windows.
2. AI    - a local contextual entity model (names, organisations,
           addresses, labelled identifiers, sensitive clauses) scored as a
           logistic over hand-weighted features, plus an optional Claude
           pass (see llm.py) for documents that are NOT confidential.
3. TRAPS - things that defeat naive "censor bar" redaction: text already
           sitting under a black box, invisible / white / microscopic text.

When two layers find the same span their confidences combine as a noisy-OR
and the sources are listed together (e.g. ["code", "ai"]).
"""
import math
import re

CATEGORIES = ["Personal Information", "Financial", "Confidential", "Legal", "Custom"]

# type -> (label, category, auto-approve when confident)
TYPES = {
    "email": ("Email", "Personal Information", True),
    "phone": ("Phone", "Personal Information", True),
    "name": ("Personal Name", "Personal Information", True),
    "address": ("Address", "Personal Information", True),
    "postcode": ("Postcode", "Personal Information", True),
    "dob": ("Date of Birth", "Personal Information", True),
    "date": ("Date", "Legal", False),
    "national_id": ("National ID", "Personal Information", True),
    "passport": ("Passport No.", "Personal Information", True),
    "id_number": ("ID / Reference", "Confidential", True),
    "health": ("Health Info", "Personal Information", False),
    "iban": ("IBAN", "Financial", True),
    "sort_code": ("Sort Code", "Financial", True),
    "account_number": ("Account No.", "Financial", True),
    "card": ("Card Number", "Financial", True),
    "amount": ("Amount", "Financial", False),
    "vat": ("VAT No.", "Financial", True),
    "ip": ("IP Address", "Confidential", True),
    "credential": ("Credential", "Confidential", True),
    "organisation": ("Organisation", "Confidential", False),
    "clause": ("Sensitive Clause", "Confidential", False),
    "case_number": ("Case Number", "Legal", True),
    "legal_clause": ("Legal Clause", "Legal", False),
    "hidden_text": ("Hidden Text", "Confidential", True),
    "search": ("Search Match", "Custom", True),
    "manual_text": ("Selected Text", "Custom", True),
    "area": ("Area", "Custom", True),
    "freehand": ("Freehand", "Custom", True),
}

AUTO_APPROVE = 0.90

MONTHS = "jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|jun(?:e)?|jul(?:y)?|aug(?:ust)?|sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?"
DATE_RE = re.compile(
    r"\b(?:\d{1,2}(?:st|nd|rd|th)?\s+(?:%s)\.?,?\s+\d{4}"
    r"|(?:%s)\.?\s+\d{1,2}(?:st|nd|rd|th)?,?\s+\d{4}"
    r"|\d{1,2}[/.-]\d{1,2}[/.-](?:\d{4}|\d{2})"
    r"|\d{4}-\d{2}-\d{2})\b" % (MONTHS, MONTHS), re.I)


def iban_valid(s):
    s = re.sub(r"\s", "", s).upper()
    if not re.fullmatch(r"[A-Z]{2}\d{2}[A-Z0-9]{10,30}", s):
        return False
    r = s[4:] + s[:4]
    num = "".join(str(int(c, 36)) for c in r)
    return int(num) % 97 == 1


def luhn_valid(s):
    d = [int(c) for c in s if c.isdigit()]
    if not 13 <= len(d) <= 19:
        return False
    tot = 0
    for i, v in enumerate(reversed(d)):
        if i % 2:
            v *= 2
            if v > 9:
                v -= 9
        tot += v
    return tot % 10 == 0


def ctx_before(text, start, n=40):
    return text[max(0, start - n):start].lower()


def has_ctx(text, start, words, n=40):
    c = ctx_before(text, start, n)
    return any(w in c for w in words)


def sig(x):
    return 1 / (1 + math.exp(-x))


# --------------------------------------------------------------- CODE rules
def rule_matches(text):
    """Yield (type, start, end, confidence, reason)."""
    out = []

    def add(t, m, conf, why, g=0):
        out.append((t, m.start(g), m.end(g), conf, why))

    for m in re.finditer(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b", text):
        add("email", m, 0.97, "email address pattern")

    for m in re.finditer(r"(?<![\w+])(\+\d{1,3}[\s.-]?)?\(?0?\d{2,5}\)?[\s.-]?\d{3,4}[\s.-]?\d{3,4}\b", text):
        digits = re.sub(r"\D", "", m.group())
        if not 10 <= len(digits) <= 13:
            continue
        if re.fullmatch(r"\d{8}", digits):
            continue
        ctx = has_ctx(text, m.start(), ["phone", "tel", "mobile", "call", "fax", "contact"])
        intl = m.group().startswith("+") or m.group().startswith("0") or m.group().startswith("(")
        if not (ctx or intl):
            continue
        # don't swallow sort-code/account/card style numbers
        if has_ctx(text, m.start(), ["account", "iban", "card", "sort"], 25) and not ctx:
            continue
        add("phone", m, 0.99 if ctx else 0.88, "phone number" + (" with label" if ctx else ""))

    for m in re.finditer(r"\b[A-Z]{2}\d{2}(?:[ ]?[A-Z0-9]{4}){3,7}(?:[ ]?[A-Z0-9]{1,3})?\b", text):
        if iban_valid(m.group()):
            add("iban", m, 0.99, "IBAN with valid mod-97 checksum")
        elif has_ctx(text, m.start(), ["iban"]):
            add("iban", m, 0.80, "IBAN label, checksum failed")

    for m in re.finditer(r"\b\d{2}-\d{2}-\d{2}\b", text):
        ctx = has_ctx(text, m.start(), ["sort"])
        add("sort_code", m, 0.99 if ctx else 0.72, "UK sort code" + (" with label" if ctx else " shape"))

    for m in re.finditer(r"\b\d{8}\b", text):
        if has_ctx(text, m.start(), ["account", "acct", "a/c"], 30):
            add("account_number", m, 0.97, "8-digit number after account label")

    for m in re.finditer(r"\b(?:\d[ -]?){12,18}\d\b", text):
        if luhn_valid(m.group()):
            add("card", m, 0.98, "card number with valid Luhn checksum")

    for m in re.finditer(r"\b(?!BG|GB|NK|KN|TN|NT|ZZ)[A-CEGHJ-PR-TW-Z][A-CEGHJ-NPR-TW-Z]\s?\d{2}\s?\d{2}\s?\d{2}\s?[A-D]\b", text):
        add("national_id", m, 0.96, "UK National Insurance number")
    for m in re.finditer(r"\b\d{3}-\d{2}-\d{4}\b", text):
        ctx = has_ctx(text, m.start(), ["ssn", "social security"])
        add("national_id", m, 0.97 if ctx else 0.85, "US SSN shape")

    for m in re.finditer(r"(passport(?:\s+(?:no\.?|number))?\s*[:#]?\s*)([A-Z0-9]{6,9})\b", text, re.I):
        add("passport", m, 0.96, "passport number after label", 2)

    for m in DATE_RE.finditer(text):
        if has_ctx(text, m.start(), ["born", "birth", "dob", "d.o.b"], 30):
            add("dob", m, 0.98, "date next to a date-of-birth label")
        else:
            add("date", m, 0.93, "calendar date")

    for m in re.finditer(r"(?:[£$€]\s?\d{1,3}(?:,\d{3})*(?:\.\d{2})?(?:\s?(?:k|m|million|bn))?|\b\d{1,3}(?:,\d{3})+(?:\.\d{2})?\s?(?:GBP|USD|EUR)\b)", text):
        add("amount", m, 0.96, "currency amount")

    for m in re.finditer(r"\b(?:GIR ?0AA|[A-PR-UWYZ][A-HK-Y]?\d[A-Z\d]? ?\d[ABD-HJLNP-UW-Z]{2})\b", text):
        add("postcode", m, 0.90, "UK postcode")

    for m in re.finditer(r"\b(?:(?:25[0-5]|2[0-4]\d|1?\d?\d)\.){3}(?:25[0-5]|2[0-4]\d|1?\d?\d)\b", text):
        add("ip", m, 0.92, "IPv4 address")

    for m in re.finditer(r"\bGB ?\d{3} ?\d{4} ?\d{2}\b", text):
        add("vat", m, 0.93, "UK VAT number")

    for m in re.finditer(r"\b(?:case|claim|matter|docket|court ref(?:erence)?)\s*(?:no\.?|number|#|ref\.?)?\s*[:#]?\s*([A-Z0-9][A-Z0-9/\-]{4,})", text, re.I):
        if re.search(r"\d", m.group(1)):
            add("case_number", m, 0.95, "case / claim number", 1)

    for m in re.finditer(r"\b(?:password|passcode|pin|api[ _-]?key|secret|token)\s*(?:is|:|=)\s*(\S{4,})", text, re.I):
        add("credential", m, 0.97, "credential disclosed in text", 1)
    return out


def sentences(text):
    """Sentence spans. Lines are joined only when the previous line looks
    wrapped (long, no terminal punctuation / colon)."""
    spans, start = [], None
    lines = []
    pos = 0
    for ln in text.split("\n"):
        lines.append((pos, pos + len(ln), ln)); pos += len(ln) + 1
    cur = None
    for a, b, ln in lines:
        if not ln.strip():
            continue
        if cur is not None:
            prev = text[cur[0]:cur[1]].rstrip()
            last_line = prev.split("\n")[-1]
            if len(last_line) > 55 and not prev.endswith((".", ":", "!", "?")):
                cur[1] = b
                continue
            spans.append(tuple(cur))
        cur = [a, b]
    if cur:
        spans.append(tuple(cur))
    out = []
    for a, b in spans:
        for m in re.finditer(r"[^.!?]+(?:[.!?](?=\s|$)|$)", text[a:b]):
            if m.group().strip():
                out.append((a + m.start(), a + m.end()))
    return out


# ------------------------------------------------------- AI: local entity model
FIRST = set("""james john robert michael william david richard joseph thomas charles christopher daniel matthew anthony mark
donald steven paul andrew joshua kenneth kevin brian george timothy ronald edward jason jeffrey ryan jacob gary nicholas eric
jonathan stephen larry justin scott brandon benjamin samuel gregory alexander frank patrick raymond jack dennis jerry tyler
aaron jose adam nathan henry douglas zachary peter kyle oliver harry noah leo charlie freddie alfie arthur theo archie oscar
mary patricia jennifer linda elizabeth barbara susan jessica sarah karen lisa nancy betty margaret sandra ashley kimberly
emily donna michelle carol amanda dorothy melissa deborah stephanie rebecca sharon laura cynthia kathleen amy angela shirley
anna brenda pamela emma nicole helen samantha katherine christine debra rachel carolyn janet catherine maria heather diane
ruth julie olivia joyce virginia victoria kelly lauren christina joan evelyn judith megan andrea cheryl hannah jacqueline
martha gloria teresa ann sara madison frances kathryn janice jean abigail alice judy sophia grace denise amber doris marilyn
danielle beverly isabella theresa diana natalie brittany charlotte marie kayla alexis lori amelia isla ava mia ella poppy
priya raj amir fatima mohammed muhammad ahmed aisha wei li chen yuki hiroshi carlos sofia lucas mateo elena ivan olga
alex morgan jordan taylor casey jamie sam chris pat lee kim""".split())
SURN = set("""smith jones williams taylor brown davies evans wilson thomas johnson roberts robinson thompson wright walker white
edwards hughes green hall lewis harris clarke patel jackson wood turner martin cooper hill ward morris moore clark lee king
baker harrison morgan allen james scott phillips watson davis parker price bennett young griffiths mitchell kelly cook carter
richardson bailey collins bell shaw murphy miller cox richards khan marshall anderson simpson ellis adams singh begum wilkinson
foster chapman powell webb rogers gray mason ali hunt hussain campbell matthews owen palmer holmes mills barnes knight lloyd
butler russell barker fisher stevens jenkins murray dixon harvey graham pearson ahmed fletcher walsh kaur gibson howard andrews
stewart elliott reynolds saunders payne fox ford pearce day brooks west lawrence cole atkinson bradley spencer gill dawson
ball burton o'brien watts rose booth perry ryan grant wells armstrong francis rees hayes hart hudson newman barrett webster
hunter gregory carr lowe page marsh riley dunn woods hamilton connor garcia rodriguez martinez hernandez lopez gonzalez nguyen
wang zhang chen kumar sharma""".split())
STOP = set("""the this that agreement client company services service party parties schedule section clause page date payment
details account name address email phone sort number iban confidential information both agree terms limited bank street road
avenue lane united kingdom england london manchester birmingham dear yours sincerely signed witness director employee
employer contract total fee invoice policy data protection general conditions court high justice claim case settlement
monday tuesday wednesday thursday friday saturday sunday january february march april may june july august september october
november december north south east west new old upper lower great saint st appendix annex exhibit article notice
medical history salary review summary report private strictly internal only personal financial legal custom office plc ltd
solutions group holdings systems technologies consulting partners ventures capital""".split())
TITLES = {"mr", "mrs", "ms", "miss", "dr", "prof", "sir", "dame", "lord", "lady"}
CUES = ["name:", "between", " and ", " by ", "signed", "attn", "attention", "dear", "witness", "employee:", "client:",
        "contact", "from:", "to:", "patient", "beneficiary", "director", "manager", "prepared for", "c/o", "tenant", "landlord"]
ORG_SUFFIX = r"(?:Ltd|Limited|LLC|Inc|PLC|plc|GmbH|LLP|Corp|Corporation|Group|Holdings)"
STREET = r"(?:Street|St|Road|Rd|Avenue|Ave|Lane|Ln|Drive|Close|Way|Place|Court|Crescent|Terrace|Boulevard|Blvd|Square|Gardens|Grove|Hill|Park|Row|Walk|Mews|Parade)"

NAME_RE = re.compile(
    r"(?:(?P<title>Mr|Mrs|Ms|Miss|Dr|Prof|Sir|Dame)\.?\s+)?"
    r"(?P<n>[A-Z][a-z]+(?:[-'][A-Z][a-z]+)?(?:[ \t]+[A-Z]\.?)?(?:[ \t]+[A-Z][a-z]+(?:[-'][A-Z][a-z]+)?){1,2}"
    r"|[A-Z]{2,}(?:[ \t]+[A-Z]{2,}){1,2})\b")

SENSITIVE_LEXICON = {
    "clause": {"confidential": 1.2, "strictly": .6, "trade secret": 2.2, "proprietary": 1.0, "not be disclosed": 1.6,
               "non-disclosure": 1.4, "salary": 1.8, "bonus": 1.0, "disciplinary": 1.8, "dismissal": 1.5,
               "internal only": 1.6, "do not share": 1.6, "acquisition": 1.0, "redundan": 1.4},
    "legal_clause": {"without prejudice": 2.6, "settlement": 1.6, "privileged": 1.8, "litigation": 1.6,
                     "indemnif": 1.0, "court": .8, "tribunal": 1.4, "claimant": 1.2, "defendant": 1.2,
                     "injunction": 1.6, "liabilit": .7, "legal advice": 1.8, "arbitration": 1.0},
    "health": {"diagnos": 2.2, "medical": 1.6, "condition": .7, "medication": 1.8, "therapy": 1.4, "disability": 1.8,
               "pregnan": 1.8, "mental health": 2.2, "sick leave": 1.6, "hospital": 1.2, "treatment": 1.0},
}


def name_score(text, m):
    toks = re.split(r"[ \t]+", m.group("n"))
    toks_l = [t.strip(".").lower() for t in toks]
    f, why = -1.4, []
    if m.group("title"):
        f += 2.8; why.append("title")
    if toks_l[0] in FIRST:
        f += 2.2; why.append("known first name")
    if toks_l[-1] in SURN:
        f += 1.3; why.append("known surname")
    stops = sum(1 for t in toks_l if t in STOP)
    f -= 3.0 * stops
    c = ctx_before(text, m.start(), 28)
    if any(q in c for q in CUES):
        f += 0.9; why.append("introduced by a cue")
    after = text[m.end():m.end() + 14]
    if re.match(r"\s*" + ORG_SUFFIX + r"\b", after):
        f -= 6
    if toks[0].isupper() and len(toks[0]) > 1:  # ALL-CAPS: only trust with gazetteer hits
        f -= 1.0 if toks_l[0] in FIRST and toks_l[-1] in SURN else 4
    # sentence-initial capitalised common phrase ("Both Parties")
    return sig(f), why


def ai_matches(text):
    out = []
    for m in NAME_RE.finditer(text):
        conf, why = name_score(text, m)
        if conf >= 0.5:
            s = m.start("title") if m.group("title") else m.start("n")
            out.append(("name", s, m.end("n"), min(conf, 0.995), "local NER: " + ", ".join(why or ["capitalised sequence"])))

    for m in re.finditer(r"\b(?:Mr|Mrs|Ms|Miss|Dr|Prof)\.?[ \t]+[A-Z][a-z]+(?:[-'][A-Z][a-z]+)?\b(?![ \t]+[A-Z][a-z])", text):
        out.append(("name", m.start(), m.end(), 0.93, "local NER: title + surname"))

    for m in re.finditer(r"\b([A-Z][A-Za-z&]+(?:[ \t]+[A-Z][A-Za-z&]+){0,4})[ \t]+" + ORG_SUFFIX + r"\b", text):
        out.append(("organisation", m.start(), m.end(), 0.86, "local NER: company suffix"))

    # addresses: house number + street suffix, extended over locality lines and postcode
    for m in re.finditer(r"\b(?:Flat \d+[A-Za-z]?,?\s+)?\d{1,5}[A-Za-z]?\s+(?:[A-Z][a-z]+\s+){1,3}" + STREET + r"\b\.?", text):
        end = m.end()
        conf, why = 0.80, ["house number + street type"]
        rest = text[end:end + 90]
        ext = re.match(r"(,?[ \t]*\n?[ \t]*(?:[A-Z][A-Za-z]+(?:[ \t]+[A-Z][A-Za-z]+)*,?[ \t]*)?"
                       r"(?:[A-PR-UWYZ][A-HK-Y]?\d[A-Z\d]? ?\d[ABD-HJLNP-UW-Z]{2}|[A-Z]{2}\s\d{5}))", rest)
        if ext:
            end += len(ext.group(1)); conf = 0.96; why.append("postcode")
        else:
            ext = re.match(r",?[ \t]*\n?[ \t]*[A-Z][a-z]+(?:[ \t]+[A-Z][a-z]+)?\b", rest)
            if ext:
                end += len(ext.group()); conf = 0.88; why.append("locality line")
        out.append(("address", m.start(), end, conf, "local NER: " + ", ".join(why)))

    # labelled identifiers  "Employee ID: EMP-20931", "Policy Number: PX99-112"
    for m in re.finditer(r"((?:[A-Z][A-Za-z]*[ \t]){0,3}(?:ID|No\.?|Number|Ref(?:erence)?|Code|Policy|Licen[cs]e|Membership|Customer)[ \t]*[:#][ \t]*)([A-Z0-9][A-Za-z0-9/\-]{3,})", text):
        label = m.group(1).lower()
        if any(k in label for k in ("sort", "account", "case", "claim", "phone", "passport", "post")):
            continue
        if not re.search(r"\d", m.group(2)):
            continue
        out.append(("id_number", m.start(2), m.end(2), 0.90, "local NER: value after identifier label '%s'" % m.group(1).strip(" :#")))

    # sentence-level sensitivity classifier
    for st0, en0 in sentences(text):
        s = text[st0:en0]
        sm = type("M", (), {"start": lambda self, a=st0: a, "end": lambda self, b=en0: b})()
        sl = s.lower()
        if len(s) < 25:
            continue
        for typ, lex in SENSITIVE_LEXICON.items():
            score = sum(w for k, w in lex.items() if k in sl)
            if score <= 0:
                continue
            conf = sig(score * 1.6 - 3.2)
            if conf >= 0.55:
                st = sm.start() + (len(s) - len(s.lstrip()))
                out.append((typ, st, sm.end(), round(min(conf, 0.94), 3),
                            "local classifier: " + ", ".join(k for k in lex if k in sl)))
    return out


# --------------------------------------------------------------------- TRAPS
def _dark(c):
    return c is not None and len(c) >= 3 and max(c[:3]) < 0.25


def trap_regions(page):
    """Rectangles of text that is present in the text layer but not visible:
    under an existing filled dark box, invisible render mode, white, or tiny."""
    import pymupdf
    boxes = []
    for d in page.get_drawings():
        if d.get("fill") is not None and _dark(d["fill"]) and (d.get("fill_opacity") or 1) > 0.9:
            r = d["rect"]
            if r.width > 4 and r.height > 4:
                boxes.append(r)
    found = []
    for sp in page.get_texttrace():
        txt = "".join(chr(c[0]) for c in sp["chars"]).strip()
        if not txt:
            continue
        bb = pymupdf.Rect(sp["bbox"])
        reason = None
        if sp["type"] == 3 or sp.get("opacity", 1) == 0:
            reason = "invisible text (render mode 3 / zero opacity)"
        elif sp["color"] and len(sp["color"]) >= 3 and min(sp["color"][:3]) > 0.95:
            reason = "white text on the page (invisible to a reader, copyable)"
        elif sp["size"] < 2:
            reason = "microscopic text (%.1fpt)" % sp["size"]
        if reason:
            if not abs(bb & page.rect):
                reason = "text placed outside the visible page"
            found.append((bb, reason))
            continue
        # per character: glyphs whose centre sits under an opaque dark box
        hidden = None
        for ch in sp["chars"]:
            if chr(ch[0]).isspace():
                continue
            cb = pymupdf.Rect(ch[3])
            c = pymupdf.Point((cb.x0 + cb.x1) / 2, (cb.y0 + cb.y1) / 2)
            if any(c in b for b in boxes):
                hidden = cb if hidden is None else hidden | cb
        if hidden is not None:
            found.append((hidden, "text under an existing black box (a censor bar, not a redaction)"))
    return found


def find_traps(page, pt):
    """Map trap regions to character spans in the PageText."""
    out = []
    for bb, reason in trap_regions(page):
        ranges = pt.ranges_in_rect((bb.x0 - 0.5, bb.y0 - 0.5, bb.x1 + 0.5, bb.y1 + 0.5))
        for s, e in ranges:
            if pt.text[s:e].strip():
                out.append(("hidden_text", s, e, 0.99, reason))
    return out


# --------------------------------------------------------------------- merge
TYPE_PRIORITY = ["hidden_text", "iban", "card", "national_id", "passport", "credential", "email", "account_number",
                 "sort_code", "phone", "dob", "case_number", "vat", "ip", "id_number", "address", "name",
                 "organisation", "amount", "date", "postcode", "health", "legal_clause", "clause"]


def merge(cands):
    """cands: list of (type, start, end, conf, reason, source). Overlapping
    spans of compatible kinds merge; sentence-level clauses stay separate."""
    clauses = {"clause", "legal_clause", "health"}
    pr = {t: i for i, t in enumerate(TYPE_PRIORITY)}
    items = []
    for t, s, e, c, why, src in sorted(cands, key=lambda x: (pr.get(x[0], 99), x[1])):
        placed = False
        for it in items:
            if (t in clauses) != (it["type"] in clauses):
                continue
            ov = min(e, it["end"]) - max(s, it["start"])
            if ov <= 0:
                continue
            short = min(e - s, it["end"] - it["start"])
            if ov / max(short, 1) >= 0.5:
                if t == "postcode" and it["type"] == "address":
                    pass
                if t == it["type"] or src not in it["sources"]:
                    it["conf"] = 1 - (1 - it["conf"]) * (1 - c * 0.5) if src not in it["sources"] else max(it["conf"], c)
                if src not in it["sources"]:
                    it["sources"].append(src)
                it["start"], it["end"] = min(it["start"], s), max(it["end"], e)
                if t == "hidden_text" or (pr.get(t, 99) < pr.get(it["type"], 99) and it["type"] != "hidden_text"):
                    it["type"] = t
                it["reasons"].append(why)
                placed = True
                break
        if not placed:
            items.append({"type": t, "start": s, "end": e, "conf": c, "sources": [src], "reasons": [why]})
    return items


def detect_page(page, pt, extra=None):
    cands = [(*r, "code") for r in rule_matches(pt.text)]
    cands += [(*r, "ai") for r in ai_matches(pt.text)]
    cands += [(*r, "trap") for r in find_traps(page, pt)]
    cands += list(extra or [])
    items = merge(cands)
    # a bare postcode inside an address is part of that address
    res = []
    for it in items:
        txt = pt.text[it["start"]:it["end"]].strip()
        if not txt:
            continue
        rects = pt.rects(it["start"], it["end"])
        if not rects:
            continue
        res.append({**it, "text": re.sub(r"\s+", " ", txt), "rects": rects})
    return res
