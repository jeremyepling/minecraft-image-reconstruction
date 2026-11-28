from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from PIL import Image, ImageChops

from benchmark.label_floating_evidence import build_title, label_review_images


class FloatingReviewLabelsTest(unittest.TestCase):
    def test_front_id_is_readable_and_retains_case_number(self):
        self.assertEqual(build_title("front-081-crane-full-noon"), "Crane 081")
        self.assertEqual(build_title("front-066-gabled-hall-decorative-morning"), "Gabled Hall 066")
        self.assertEqual(build_title("custom-id", "Workshop"), "Workshop")

    def test_review_copy_adds_a_banner_and_preserves_source_pixels(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            marker = "front-081-crane-full-noon"
            source = root / "assets" / marker / "changes.webp"
            source.parent.mkdir(parents=True)
            Image.new("RGB", (640, 90), "#e09040").save(source, lossless=True)
            manifest = {"cases": [{"id": marker, "title": "Crane", "modes": [
                {"url": f"assets/{marker}/changes.webp", "label": "Changes"},
            ]}]}
            count = label_review_images(manifest, root / "assets", root / "labeled")
            self.assertEqual(count, 1)
            with Image.open(source) as original, Image.open(root / "labeled" / marker / "changes.png") as labeled:
                banner = labeled.height - original.height
                self.assertGreater(banner, 0)
                self.assertIsNone(ImageChops.difference(
                    labeled.crop((0, banner, original.width, labeled.height)), original).getbbox())
                header = labeled.crop((0, 0, labeled.width, banner))
                self.assertIsNotNone(ImageChops.difference(
                    header, Image.new("RGB", header.size, header.getpixel((0, 0)))).getbbox())
