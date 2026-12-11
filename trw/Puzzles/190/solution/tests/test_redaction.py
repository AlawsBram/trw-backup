"""RedactAI tests:  .venv/bin/python -m unittest discover -s tests -v"""
import json
import os
import re
import sys
import threading
import time
import types
import unittest
import urllib.error
import urllib.request

import pymupdf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from redactor import core, detect, llm, redact, sample, textmap  # noqa: E402
import server  # noqa: E402

SAMPLE = sample.build()


def all_text(data):
    d = pymupdf.open(stream=data, filetype="pdf")
    t = "\n".join(p.get_text() for p in d)
    d.close()
    return re.sub(r"\s+", " ", t)


def session(conf=False):
    return core.create(SAMPLE, "Client_Contract.pdf", conf)


def find(s, typ, text=None):
    return [i for i in s.items.values() if i["type"] == typ and (text is None or text in i["text"])]


class Detection(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.s = session()

    def test_core_pii_found(self):
        want = [("email", "john.smith@email.com"), ("phone", "+44 7700 900123"), ("iban", "GB82 WEST 1234 5698 7654 32"),
                ("sort_code", "20-45-78"), ("account_number", "12345678"), ("name", "John Michael Smith"),
                ("address", "123 Oak Avenue"), ("dob", "04/11/1985"), ("national_id", "JR 12 34 56 C"),
                ("passport", "533401217"), ("card", "4111 1111 1111 1111"), ("case_number", "HC-2023-001874"),
                ("id_number", "EMP-20931"), ("name", "Mr Raj Patel"), ("amount", "£25,000.00"), ("date", "17 March 2024")]
        for typ, txt in want:
            self.assertTrue(find(self.s, typ, txt), "missing %s %s" % (typ, txt))

    def test_code_and_ai_both_contribute_with_confidence(self):
        srcs = {x for i in self.s.items.values() for x in i["sources"]}
        self.assertTrue({"code", "ai", "trap"} <= srcs)
        addr = find(self.s, "address", "12 King Street")[0]
        self.assertIn("code", addr["sources"]); self.assertIn("ai", addr["sources"])  # postcode rule + NER merged
        for i in self.s.items.values():
            self.assertTrue(0 < i["conf"] <= 1)
            self.assertIn(i["category"], detect.CATEGORIES)

    def test_hidden_text_traps(self):
        h = find(self.s, "hidden_text")
        texts = " | ".join(i["text"] for i in h)
        self.assertIn("Peter Walsh", texts)       # under an existing black box
        self.assertIn("Tr0ub4dor&3", texts)       # white text
        self.assertIn("45 Elm Road", texts)       # render mode 3
        self.assertTrue(all(i["status"] == "approved" for i in h))

    def test_no_false_names(self):
        names = [i["text"] for i in find(self.s, "name")]
        for bad in ("Both Parties", "Acme Solutions", "Payment Details", "High Court", "Global Freight"):
            self.assertFalse(any(bad.lower() in n.lower() for n in names), names)

    def test_validators(self):
        self.assertTrue(detect.iban_valid("GB82 WEST 1234 5698 7654 32"))
        self.assertFalse(detect.iban_valid("GB82 WEST 1234 5698 7654 33"))
        self.assertTrue(detect.luhn_valid("4111 1111 1111 1111"))
        self.assertFalse(detect.luhn_valid("4111 1111 1111 1112"))

    def test_metadata_and_carriers_warned(self):
        w = " ".join(self.s.warnings)
        for k in ("Metadata", "XMP", "attachment", "annotation", "bookmark"):
            self.assertIn(k, w)


class Redaction(unittest.TestCase):
    def setUp(self):
        self.s = session()
        self.items = list(self.s.items.values())

    def test_ctrl_a_copy_finds_nothing(self):
        out, ver = redact.export(SAMPLE, self.items, {})
        self.assertTrue(ver["ok"], ver)
        text = all_text(out)
        for i in self.items:
            if i["status"] == "approved":
                self.assertNotIn(i["text"], text, i["type"])
        # sanity: unredacted context survives
        self.assertIn("CLIENT SERVICE AGREEMENT", text)
        self.assertIn("Account Number:", text)

    def test_rejected_items_are_kept(self):
        it = find(self.s, "email", "john.smith")[0]
        self.s.set_status([it["id"]], "rejected")
        out, ver = redact.export(SAMPLE, list(self.s.items.values()), {})
        self.assertIn("john.smith@email.com", all_text(out))

    def test_censor_bar_text_really_gone(self):
        out, _ = redact.export(SAMPLE, self.items, {})
        t = all_text(out)
        for leak in ("Peter Walsh", "180,000", "Tr0ub4dor", "Elm Road", "JR 12 34 56 C", "GB82"):
            self.assertNotIn(leak, t)
        raw = out + b"".join(pymupdf.open(stream=out).xref_stream(x) or b"" for x in range(1, pymupdf.open(stream=out).xref_length())
                             if pymupdf.open(stream=out).xref_is_stream(x))
        self.assertNotIn(b"Walsh", raw)

    def test_metadata_attachments_annotations_removed(self):
        out, ver = redact.export(SAMPLE, self.items, {})
        d = pymupdf.open(stream=out)
        self.assertFalse({k: v for k, v in d.metadata.items() if v and k not in ("format", "encryption")})
        self.assertEqual(d.get_xml_metadata(), "")
        self.assertEqual(d.embfile_count(), 0)
        self.assertEqual(sum(len(list(p.annots() or [])) for p in d), 0)
        self.assertEqual(d.get_toc(), [])
        self.assertNotIn(b"Alex Morgan", out)
        self.assertEqual(out.count(b"%%EOF"), 1)

    def test_fake_redaction_is_caught_by_verifier(self):
        """A black rectangle drawn on top (the classic mistake) must FAIL verification."""
        d = pymupdf.open(stream=SAMPLE)
        appr = [i for i in self.items if i["status"] == "approved"]
        for i in appr:
            for r in i["rects"]:
                d[i["page"]].draw_rect(pymupdf.Rect(r), color=(0, 0, 0), fill=(0, 0, 0))
        fake = d.tobytes()
        ver = redact.verify(fake, appr, self.items)
        self.assertFalse(ver["ok"])
        failed = {c["key"] for c in ver["checks"] if not c["ok"]}
        self.assertTrue({"content", "copy", "hidden", "metadata"} <= failed, failed)

    def test_layout_of_remaining_text_unchanged(self):
        """Glyphs after a redaction must not shift (regression: MuPDF 1.28 shifted them left by one glyph)."""
        d = pymupdf.open(); p = d.new_page()
        p.insert_text((50, 100), "AAAA BBBB CCCC", fontsize=20)
        before = [c[3][0] for sp in p.get_texttrace() for c in sp["chars"] if chr(c[0]) == "C"]
        r = p.search_for("BBBB")[0]
        items = [{"id": "x", "page": 0, "type": "manual_text", "text": "BBBB", "rects": [list(r)], "status": "approved", "category": "Custom"}]
        out, ver = redact.export(d.tobytes(), items, {})
        after = [c[3][0] for sp in pymupdf.open(stream=out)[0].get_texttrace() for c in sp["chars"] if chr(c[0]) == "C"]
        self.assertEqual([round(x, 1) for x in before], [round(x, 1) for x in after])
        self.assertTrue(ver["ok"])

    def test_area_redaction_removes_text_and_image_pixels(self):
        d = pymupdf.open(); p = d.new_page()
        pix = pymupdf.Pixmap(pymupdf.csRGB, pymupdf.IRect(0, 0, 40, 40), False); pix.set_rect(pix.irect, (255, 0, 0))
        p.insert_image(pymupdf.Rect(300, 300, 400, 400), pixmap=pix)
        p.insert_text((60, 120), "Signature: Jane Example", fontsize=12)
        s = core.create(d.tobytes(), "img.pdf")
        s.add_area(0, [50, 100, 420, 420])
        out, ver = redact.export(s.data(), list(s.items.values()), {})
        self.assertTrue(ver["ok"], ver)
        o = pymupdf.open(stream=out)
        self.assertNotIn("Jane", o[0].get_text())
        px = o[0].get_pixmap(clip=pymupdf.Rect(340, 340, 360, 360))
        self.assertLess(max(px.pixel(5, 5)), 40)  # red image pixels replaced by the black fill
        core.remove(s.id)

    def test_text_select_search_freehand(self):
        n = self.s.add_search("Acme", regex=False)
        self.assertGreaterEqual(n, 2)
        made = self.s.add_text_select(2, [55, 300, 540, 330])
        self.s.add_freehand(0, [[60, 700], [200, 705], [300, 700]], 12)
        out, ver = redact.export(SAMPLE, list(self.s.items.values()), {})
        self.assertTrue(ver["ok"], [c for c in ver["checks"] if not c["ok"]])
        self.assertNotIn("Acme", all_text(out))
        for m in made:
            self.assertNotIn(m["text"], all_text(out))

    def test_rasterised_and_labelled_exports_verify(self):
        for opts in ({"rasterize": True}, {"style": "label"}, {"style": "white"}):
            out, ver = redact.export(SAMPLE, self.items, opts)
            self.assertTrue(ver["ok"], (opts, ver))
        out, _ = redact.export(SAMPLE, self.items, {"rasterize": True})
        self.assertEqual(all_text(out).strip(), "")

    def test_unapproved_hidden_text_blocks_export(self):
        h = find(self.s, "hidden_text", "Peter Walsh")[0]
        self.s.set_status([h["id"]], "rejected")
        info = self.s.export()
        self.assertFalse(info["ok"])
        self.assertIsNone(info["token"])

    def tearDown(self):
        core.remove(self.s.id)


class LLMAdapter(unittest.TestCase):
    def test_entities_located_in_text(self):
        text = "Prepared for Jane Q. Public, 9 Rue Exemple, Lyon. Contact Jane Q. Public later."
        payload = {"entities": [{"text": "Jane Q. Public", "type": "name", "confidence": 0.95, "reason": "person"},
                                {"text": "9 Rue Exemple, Lyon", "type": "address", "confidence": 0.9, "reason": "address"},
                                {"text": "not in text", "type": "name", "confidence": 0.9, "reason": "x"}]}
        calls = []

        class Fake:
            class messages:
                @staticmethod
                def create(**kw):
                    calls.append(kw)
                    return types.SimpleNamespace(stop_reason="end_turn", content=[types.SimpleNamespace(type="text", text=json.dumps(payload))])
        out = llm.find_entities(text, client=Fake)
        self.assertEqual(len([o for o in out if o[0] == "name"]), 2)
        self.assertEqual(text[out[0][1]:out[0][2]], "Jane Q. Public")
        self.assertEqual(calls[0]["output_config"]["format"]["type"], "json_schema")
        self.assertEqual(calls[0]["model"], llm.MODEL)

    def test_confidential_never_uses_llm(self):
        s = core.create(SAMPLE, "c.pdf", True, {"cloud_ai": True})
        self.assertFalse(s.settings["cloud_ai"])
        core.remove(s.id)


class HTTP(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv = server.ThreadingHTTPServer(("127.0.0.1", 0), server.Handler)
        cls.base = "http://127.0.0.1:%d" % cls.srv.server_address[1]
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()

    def req(self, path, body=None, method=None, headers=None, raw=False):
        data = body if isinstance(body, bytes) else (json.dumps(body).encode() if body is not None else None)
        r = urllib.request.Request(self.base + path, data=data, method=method or ("POST" if data is not None else "GET"), headers=headers or {})
        try:
            with urllib.request.urlopen(r) as resp:
                b = resp.read()
                return resp.status, (b if raw else json.loads(b)), resp.headers
        except urllib.error.HTTPError as e:
            return e.code, json.loads(e.read() or b"{}"), e.headers

    def test_confidential_flow(self):
        code, st, _ = self.req("/api/upload", SAMPLE, headers={"X-Filename": "Client_Contract.pdf", "X-Confidential": "1"})
        self.assertEqual(code, 200)
        sid = st["id"]
        blob = json.dumps(st)
        for v in ("john.smith@email.com", "12345678", "Peter Walsh", "GB82 WEST"):
            self.assertNotIn(v, blob)  # values never reach the browser
        self.assertEqual(self.req("/api/doc/%s/original" % sid)[0], 403)
        code, png, h = self.req("/api/doc/%s/page/0?mode=before" % sid, raw=True)
        self.assertEqual(h["Content-Type"], "image/png"); self.assertTrue(png.startswith(b"\x89PNG"))
        code, sr, _ = self.req("/api/doc/%s/search" % sid, {"query": "Smith"})
        self.assertGreater(sr["count"], 0); self.assertNotIn("Smith", json.dumps(sr["results"][0]["snippet"]))
        tmpdir = core.SESSIONS[sid].dir
        self.assertTrue(os.path.exists(os.path.join(tmpdir, "original.pdf")))
        code, ex, _ = self.req("/api/doc/%s/export" % sid, {})
        self.assertTrue(ex["export"]["ok"], ex["export"])
        code, pdf, h = self.req("/api/download/" + ex["export"]["token"], raw=True)
        self.assertEqual(code, 200); self.assertTrue(pdf.startswith(b"%PDF"))
        self.assertNotIn("Walsh", all_text(pdf))
        self.assertEqual(self.req("/api/download/" + ex["export"]["token"])[0], 404)  # single use
        self.assertFalse(os.path.exists(tmpdir))  # original + export wiped after download
        code, st2, _ = self.req("/api/doc/" + sid)
        self.assertTrue(st2["closed"])
        self.assertEqual(self.req("/api/doc/%s/status" % sid, {"ids": ["d1"], "status": "approved"})[0], 410)
        code, rep, h = self.req("/api/doc/%s/audit.pdf" % sid, raw=True)
        self.assertEqual(code, 200)
        self.assertNotIn("john.smith", all_text(rep))
        self.assertIn("Export downloaded", all_text(rep))
        self.assertEqual(self.req("/api/doc/" + sid, method="DELETE")[0], 200)
        self.assertEqual(self.req("/api/doc/" + sid)[0], 404)

    def test_review_actions_and_audit(self):
        code, st, _ = self.req("/api/sample", {})
        sid = st["id"]
        self.assertIn("john.smith@email.com", json.dumps(st))  # non-confidential shows values for review
        pend = [i["id"] for i in st["items"] if i["status"] == "pending"]
        code, r, _ = self.req("/api/doc/%s/status" % sid, {"ids": pend[:2], "status": "approved"})
        self.assertEqual(r["changed"], 2)
        code, r, _ = self.req("/api/doc/%s/area" % sid, {"page": 0, "rect": [300, 600, 500, 700], "category": "Legal"})
        self.assertEqual(r["state"]["items"][-1]["category"], "Legal") if r["state"]["items"][-1]["type"] == "area" else None
        events = [e["event"] for e in r["state"]["audit"]]
        self.assertIn("2 redactions approved", events); self.assertIn("Rectangle redaction added", events)
        code, png, _ = self.req("/api/doc/%s/page/0?mode=after" % sid, raw=True)
        self.assertTrue(png.startswith(b"\x89PNG"))
        tmp = core.SESSIONS[sid].dir
        self.assertEqual(self.req("/api/doc/" + sid, method="DELETE")[0], 200)
        self.assertFalse(os.path.exists(tmp))

    def test_rejects_non_pdf(self):
        self.assertEqual(self.req("/api/upload", b"hello", headers={"X-Filename": "x.pdf"})[0], 415)

    def test_idle_ttl_sweep(self):
        s = session()
        d = s.dir
        s.last = time.time() - core.TTL - 5
        core.sweep()
        self.assertNotIn(s.id, core.SESSIONS)
        self.assertFalse(os.path.exists(d))


if __name__ == "__main__":
    unittest.main()
