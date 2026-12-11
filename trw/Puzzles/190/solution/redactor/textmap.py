"""Character-level text map of a PDF page.

Every character of the page's text layer keeps its bounding box, so any
regex/AI match over the plain text maps straight back to exact rectangles
on the page (one rectangle per line the match touches).
"""
import pymupdf

FLAGS = (pymupdf.TEXT_PRESERVE_WHITESPACE | pymupdf.TEXT_PRESERVE_LIGATURES)


class PageText:
    def __init__(self, page):
        self.number = page.number
        self.width = page.rect.width
        self.height = page.rect.height
        chars, boxes, lines = [], [], []
        rd = page.get_text("rawdict", flags=FLAGS)
        lk = 0
        for b in rd["blocks"]:
            if b.get("type") != 0:
                continue
            for ln in b["lines"]:
                lk += 1
                prev = None
                for s in ln["spans"]:
                    for ch in s["chars"]:
                        c = ch["c"]
                        bb = ch["bbox"]
                        if prev is not None and c != " " and chars and chars[-1] != " ":
                            gap = bb[0] - prev[2]
                            if gap > s["size"] * 0.18:
                                chars.append(" "); boxes.append(None); lines.append(lk)
                        chars.append(c); boxes.append(tuple(bb)); lines.append(lk)
                        prev = bb
                chars.append("\n"); boxes.append(None); lines.append(lk)
            chars.append("\n"); boxes.append(None); lines.append(lk)
        self.text = "".join(chars)
        self.boxes = boxes
        self.lines = lines

    def rects(self, start, end):
        """Union of character boxes in [start,end), one rect per text line."""
        out = {}
        for i in range(start, min(end, len(self.text))):
            bb = self.boxes[i]
            if bb is None or self.text[i].isspace():
                continue
            k = self.lines[i]
            if k in out:
                r = out[k]
                out[k] = [min(r[0], bb[0]), min(r[1], bb[1]), max(r[2], bb[2]), max(r[3], bb[3])]
            else:
                out[k] = list(bb)
        return [[round(v, 2) for v in r] for r in out.values()]

    def ranges_in_rect(self, rect, min_cover=0.5):
        """Character ranges whose box centre falls inside rect (text-select tool)."""
        x0, y0, x1, y1 = rect
        hits = []
        for i, bb in enumerate(self.boxes):
            if bb is None:
                continue
            cx, cy = (bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2
            if x0 <= cx <= x1 and y0 <= cy <= y1:
                hits.append(i)
        ranges = []
        for i in hits:
            if ranges and (i == ranges[-1][1] or self.text[ranges[-1][1]:i].isspace()):
                ranges[-1][1] = i + 1
            else:
                ranges.append([i, i + 1])
        return ranges

    def chars_in_rect(self, rect):
        x0, y0, x1, y1 = rect
        s = []
        for i, bb in enumerate(self.boxes):
            if bb is None:
                continue
            cx, cy = (bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2
            if x0 <= cx <= x1 and y0 <= cy <= y1:
                s.append(self.text[i])
        return "".join(s)
