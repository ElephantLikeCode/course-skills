"""Exercise the optional checker with locally generated synthetic PDFs."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

try:
    import pymupdf
except ImportError:
    pymupdf = None

SCRIPT = (Path(__file__).resolve().parents[1] / "skills" / "lecture-translator"
          / "scripts" / "check_pdf.py")


@unittest.skipIf(pymupdf is None, "Install PyMuPDF to run the synthetic PDF checks.")
class TranslationTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.source = Path(directory.name) / "source.pdf"
        self.target = Path(directory.name) / "target.pdf"
        self.write_pdf(self.source, ["text"])

    def write_pdf(self, path, modes):
        with pymupdf.open() as doc:
            for mode in modes:
                page = doc.new_page(width=300 if mode == "wide" else 200, height=250)
                if mode == "scan":
                    with pymupdf.open(self.source) as src:
                        png = src[0].get_pixmap().tobytes("png")
                    page.insert_image(page.rect, stream=png)
                else:
                    page.insert_text((20, 40), "synthetic sample")
                    page.draw_line((20, 60), (100, 60))
            doc.save(path)

    def check(self, status, strict=True):
        args = [sys.executable, "-B", SCRIPT, self.source, self.target]
        if strict:
            args.append("--preserve-layout")
        run = subprocess.run(args, capture_output=True, text=True)
        self.assertEqual(run.returncode, status, run.stderr)
        self.assertNotIn("synthetic sample", run.stdout)
        if status == 2:
            self.assertIn("target", run.stderr)
            return
        return json.loads(run.stdout)

    def test_rasterization_is_review_only(self):
        self.write_pdf(self.target, ["scan"])
        review = self.check(0)["review"]
        self.assertEqual(review["lost_extractable_text"], [1])
        self.assertEqual(review["new_large_image"], [1])
        self.source = self.target
        same = self.check(0)
        self.assertEqual(same["source"]["no_extractable_text"], [1])
        self.assertFalse(any(same["review"].values()))

    def test_changed_count_disables_pairing(self):
        self.write_pdf(self.target, ["scan", "text"])
        self.assertEqual(self.check(0, strict=False)["pairing"], "disabled")
        report = self.check(1)
        self.assertEqual(report["pairing"], "skipped_count_mismatch")
        self.assertNotIn("review", report)

    def test_size_is_optional(self):
        self.write_pdf(self.target, ["wide"])
        self.check(0, strict=False)
        self.assertEqual(self.check(1)["size_mismatch"], [1])

    def test_missing_input(self):
        self.check(2)


if __name__ == "__main__":
    unittest.main()
