"""Regression checks for the static portfolio; no third-party packages needed."""
import base64
import hashlib
from html.parser import HTMLParser
from pathlib import Path
import struct
import unittest
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "kakr-portfolio-page"


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.elements = []
        self.scripts = []
        self._script = None

    def handle_starttag(self, tag, attrs):
        self.elements.append((tag, dict(attrs)))
        if tag == "script":
            self._script = ""

    def handle_data(self, data):
        if self._script is not None:
            self._script += data

    def handle_endtag(self, tag):
        if tag == "script" and self._script is not None:
            self.scripts.append(self._script)
            self._script = None


class PortfolioTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = (PAGE / "index.html").read_text(encoding="utf-8")
        cls.page = PageParser()
        cls.page.feed(cls.html)
        cls.page.close()

    def test_inline_script_hash_matches_csp(self):
        csp = [
            a["content"] for t, a in self.page.elements
            if t == "meta" and (a.get("http-equiv") or "").lower() == "content-security-policy"
        ]
        self.assertEqual(len(csp), 1)
        directives = {
            parts[0]: parts[1:]
            for item in csp[0].split(";") if (parts := item.split())
        }
        self.assertEqual(directives.get("default-src"), ["'none'"])
        self.assertEqual(directives.get("base-uri"), ["'none'"])
        self.assertEqual(directives.get("form-action"), ["'none'"])
        self.assertTrue(self.page.scripts, "Expected portfolio interaction script")
        expected = {
            "'sha256-" + base64.b64encode(hashlib.sha256(s.encode("utf-8")).digest()).decode() + "'"
            for s in self.page.scripts
        }
        self.assertEqual(set(directives.get("script-src", [])), expected)
        self.assertFalse(any("src" in a for t, a in self.page.elements if t == "script"))

    def test_external_links_use_https_and_noopener(self):
        for tag, attrs in self.page.elements:
            if tag != "a" or not attrs.get("href"):
                continue
            href = attrs["href"]
            scheme = urlsplit(href).scheme.lower()
            self.assertIn(scheme, ("https", "mailto", ""), href)
            if attrs.get("target") == "_blank":
                self.assertIn("noopener", (attrs.get("rel") or "").split(), href)
                self.assertIn("noreferrer", (attrs.get("rel") or "").split(), href)

    def test_dom_has_unique_required_controls(self):
        ids = [a["id"] for _, a in self.page.elements if "id" in a]
        self.assertEqual(len(ids), len(set(ids)))
        for expected in ("copy", "share", "toast"):
            self.assertIn(expected, ids)
        self.assertTrue(any(t == "a" and (a.get("href") or "").startswith("mailto:") for t, a in self.page.elements))

    def test_share_image_and_metadata(self):
        metas = {a.get("property"): a.get("content") for t, a in self.page.elements if t == "meta"}
        self.assertEqual(urlsplit(metas["og:image"]).scheme, "https")
        self.assertEqual(Path(urlsplit(metas["og:image"]).path).name, "preview.png")
        data = (PAGE / "preview.png").read_bytes()
        self.assertEqual(data[:8], b"\x89PNG\r\n\x1a\n")
        self.assertEqual(data[12:16], b"IHDR")
        self.assertEqual(struct.unpack(">II", data[16:24]), (1200, 630))


if __name__ == "__main__":
    unittest.main()
