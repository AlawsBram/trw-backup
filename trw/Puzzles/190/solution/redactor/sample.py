"""Generates the demo contract used by the UI's "Load sample" button and the tests.

It deliberately contains the traps that fool fake redaction tools:
  * a black rectangle drawn over live text (a "censor bar")
  * white text and render-mode-3 invisible text
  * identifying metadata (Info dict + XMP), a sticky-note annotation,
    an embedded file attachment and a bookmark that names a person.
"""
import os

import pymupdf

FD = os.path.join(os.path.dirname(__file__), "fonts")
REG = pymupdf.Font(fontfile=os.path.join(FD, "DejaVuSans.ttf"))
BOLD = pymupdf.Font(fontfile=os.path.join(FD, "DejaVuSans-Bold.ttf"))


def _fonts(page):
    page.insert_font(fontname="dv", fontfile=os.path.join(FD, "DejaVuSans.ttf"))
    page.insert_font(fontname="dvb", fontfile=os.path.join(FD, "DejaVuSans-Bold.ttf"))


def tlen(t, fn, size):
    return (BOLD if fn == "dvb" else REG).text_length(t, fontsize=size)

PAGES = [
    [
        ("h", "CLIENT SERVICE AGREEMENT"),
        ("p", "This Agreement is made on 17 March 2024 between:"),
        ("b", "Acme Solutions Ltd"),
        ("p", "12 King Street\nManchester, M2 4WA"),
        ("p", "and"),
        ("b", "John Michael Smith"),
        ("p", "123 Oak Avenue\nBirmingham, B15 2TT"),
        ("p", "Email: john.smith@email.com"),
        ("p", "Phone: +44 7700 900123"),
        ("h2", "1. PAYMENT DETAILS"),
        ("p", "The Client will pay the Company a fee of £25,000.00. The payment will be made to the following account:"),
        ("p", "Account Name: Acme Solutions Ltd\nSort Code: 20-45-78\nAccount Number: 12345678\nIBAN: GB82 WEST 1234 5698 7654 32"),
        ("h2", "2. CONFIDENTIAL INFORMATION"),
        ("p", "Both parties agree to keep all confidential information disclosed under this Agreement strictly confidential and it must not be disclosed to any third party."),
    ],
    [
        ("h", "SCHEDULE A - KEY PERSONNEL"),
        ("p", "Project lead: Dr Sarah Connor, Director of Operations."),
        ("p", "Date of birth: 04/11/1985\nNational Insurance: JR 12 34 56 C\nPassport Number: 533401217"),
        ("p", "Employee ID: EMP-20931\nCorporate card: 4111 1111 1111 1111"),
        ("p", "Ms Connor's annual salary of £96,500 and bonus are subject to review and must not be shared outside HR."),
        ("p", "Ms Connor was diagnosed with a long-term medical condition and is on prescribed medication; reasonable adjustments apply."),
        ("p", "Settlement paid to former contractor:"),
        ("trap", "Peter Walsh received £180,000 under NDA"),
        ("p", "Server access: VPN gateway 192.168.20.14."),
    ],
    [
        ("h", "SCHEDULE B - DISPUTES"),
        ("p", "Case No: HC-2023-001874 is pending before the High Court."),
        ("p", "Without prejudice: the Company offered a settlement of £40,000 to resolve the litigation with Global Freight Holdings."),
        ("p", "Correspondence: legal@acme-solutions.co.uk, Tel: 0161 496 0000."),
        ("p", "Signed for the Company: Emily Clarke\nWitness: Mr Raj Patel, 7 Mill Lane, Leeds LS1 4DY"),
        ("p", "Dated: 1 April 2024"),
    ],
]


def build(path=None):
    doc = pymupdf.open()
    for pi, blocks in enumerate(PAGES):
        page = doc.new_page(width=595, height=842)
        _fonts(page)
        y = 70
        for kind, txt in blocks:
            if kind in ("h", "h2"):
                size = 16 if kind == "h" else 11.5
                y += 8 if kind == "h2" else 0
                page.insert_text((60, y), txt, fontsize=size, fontname="dvb")
                y += size + 12
                continue
            if kind == "trap":
                page.insert_text((60, y), txt, fontsize=11, fontname="dv")
                tw = tlen(txt, "dv", 11)
                page.draw_rect(pymupdf.Rect(57, y - 11, 63 + tw, y + 4), color=(0, 0, 0), fill=(0, 0, 0))
                y += 26
                continue
            fn = "dvb" if kind == "b" else "dv"
            rect = pymupdf.Rect(60, y - 11, 535, y + 200)
            # wrap manually so we know how tall the paragraph is
            lines = []
            for para in txt.split("\n"):
                cur = ""
                for w in para.split(" "):
                    t = (cur + " " + w).strip()
                    if tlen(t, fn, 10.5) > 470:
                        lines.append(cur); cur = w
                    else:
                        cur = t
                lines.append(cur)
            for ln in lines:
                page.insert_text((60, y), ln, fontsize=10.5, fontname=fn)
                y += 15
            y += 9
        page.insert_text((270, 800), "Page %d of %d" % (pi + 1, len(PAGES)), fontsize=8, fontname="dv")
        if pi == 1:
            # white-on-white note and render-mode-3 OCR-style text
            page.insert_text((60, 760), "Internal note: admin password is Tr0ub4dor&3", fontsize=9, fontname="dv", color=(1, 1, 1))
            page.insert_text((60, 775), "Home address of S. Connor: 45 Elm Road, Bristol BS1 5TR", fontsize=9, fontname="dv", render_mode=3)
        if pi == 0:
            a = page.add_text_annot((540, 60), "Check fee with John Smith before signing")
            a.set_info(title="Alex Morgan")
            a.update()
    doc.set_metadata({"title": "Client Service Agreement - John Smith", "author": "Alex Morgan",
                      "subject": "Acme / J. Smith contract", "keywords": "confidential, smith, 12345678",
                      "creator": "RedactAI sample generator", "producer": "PyMuPDF"})
    doc.set_xml_metadata('<?xpacket begin="" id="W5M0MpCehiHzreSzNTczkc9d"?><x:xmpmeta xmlns:x="adobe:ns:meta/">'
                         '<rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"><rdf:Description '
                         'xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:creator>Alex Morgan</dc:creator>'
                         '</rdf:Description></rdf:RDF></x:xmpmeta><?xpacket end="w"?>')
    doc.embfile_add("negotiation-notes.txt", b"Smith will accept 20k minimum. Home phone 0121 496 0555.")
    doc.set_toc([[1, "Agreement with John Smith", 1], [1, "Personnel - Sarah Connor", 2], [1, "Disputes", 3]])
    try:
        doc.subset_fonts()
    except Exception:
        pass
    data = doc.tobytes(garbage=3, deflate=True)
    if path:
        with open(path, "wb") as f:
            f.write(data)
    return data


if __name__ == "__main__":
    import sys
    build(sys.argv[1] if len(sys.argv) > 1 else "Client_Contract.pdf")
