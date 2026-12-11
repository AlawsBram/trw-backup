"""docscan - a local Smart Document Scanner.

Pipeline: detect page contour -> order 4 corners -> perspective warp (true aspect ratio)
-> crop -> clean (shadow removal / grey / black&white) -> rotate -> OCR -> text / image / PDF.
Everything runs on this computer: OpenCV for vision, RapidOCR (ONNX models bundled in the
pip wheel) for text, a hand-written PDF writer for the searchable PDF.
"""
__version__ = "1.0.0"
