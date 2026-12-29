import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / "index.html").read_text(encoding="utf-8")


class PortfolioTest(unittest.TestCase):
    def test_tabs_open_existing_panels(self):
        bar = re.search(r'<nav class="bar".*?</nav>', HTML, re.DOTALL).group(0)
        tabs = re.findall(r'href="#([\w-]+)"', bar)
        self.assertEqual(
            tabs, ["home", "web", "video", "llm", "library", "etc", "webtoon"]
        )

    def test_internal_links_and_ids(self):
        ids = re.findall(r'\sid="([\w-]+)"', HTML)
        self.assertEqual(len(ids), len(set(ids)), "duplicate ids")
        links = re.findall(r"""href="#([\w-]+)"|'#([\w-]+)','#""", HTML)
        for target in {a or b for a, b in links}:
            self.assertIn(target, ids)

    def test_images_exist(self):
        images = set(re.findall(r'"(img/[^"]+)"', HTML))
        self.assertEqual(len(images), 44)
        for image in images:
            self.assertTrue((ROOT / image).is_file(), image)

    def test_visitor_tracking_is_kept(self):
        self.assertIn("G-73LRLXSQM6", HTML)
        self.assertIn("portfolio-visitor-tracker.jongko54.workers.dev/track", HTML)

    def test_chocomics_card(self):
        card = re.search(r'id="chocomics".*?</article>', HTML, re.DOTALL).group(0)
        self.assertIn('href="https://chocomics.keiailab.com/"', card)
        self.assertEqual(card.count('class="shot '), 2)

    def test_web_embedding_install(self):
        self.assertEqual(HTML.count("<code>npm install -g web-embedding</code>"), 2)

    def test_no_internal_network_details(self):
        self.assertNotRegex(HTML, r"\b10\.\d+\.\d+|utun\d")


if __name__ == "__main__":
    unittest.main()
