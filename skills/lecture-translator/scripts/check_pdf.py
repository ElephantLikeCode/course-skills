"""Report PDF layout and extraction signals without exporting document text."""

import argparse
import json
import sys
from collections import Counter


def inspect_pdf(pdf, path):
    with pdf.open(path) as doc:
        if not doc.is_pdf or doc.needs_pass or not doc.page_count:
            raise ValueError("Expected a readable PDF")
        pages = []
        for page in doc:
            bounds = page.rect
            large_image = any(
                (bounds & (pdf.Rect(image["bbox"]) * page.rotation_matrix)).get_area()
                >= 0.90 * bounds.get_area()
                for image in page.get_image_info()
            )
            pages.append(((bounds.width, bounds.height),
                          bool(page.get_text("text").strip()), large_image))
        return pages


def overview(pages):
    sizes = Counter(size for size, _, _ in pages)
    return {
        "page_count": len(pages),
        "sizes_pt": [{"width": w, "height": h, "count": n}
                     for (w, h), n in sizes.items()],
        "no_extractable_text": [i for i, (_, text, _) in enumerate(pages, 1) if not text],
        "large_image": [i for i, (_, _, image) in enumerate(pages, 1) if image],
    }


def compare(source, target, preserve):
    result = {"source": overview(source), "target": overview(target)}
    if not preserve:
        result["pairing"] = "disabled"
        return result, 0
    if len(source) != len(target):
        result["pairing"] = "skipped_count_mismatch"
        return result, 1

    result["pairing"] = "by_position"
    resized, lost_text, new_image = [], [], []
    for i, (before, after) in enumerate(zip(source, target), 1):
        if any(abs(a - b) > 1 for a, b in zip(before[0], after[0])):
            resized.append(i)
        if before[1] and not after[1]:
            lost_text.append(i)
        if not before[2] and after[2]:
            new_image.append(i)
    result["size_mismatch"] = resized
    result["review"] = {"lost_extractable_text": lost_text, "new_large_image": new_image}
    return result, int(bool(resized))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source")
    parser.add_argument("target")
    parser.add_argument("--preserve-layout", action="store_true",
                        help="Require equal counts and compare pages by position.")
    args = parser.parse_args()
    try:
        import pymupdf
    except ImportError:
        parser.error("PyMuPDF is required. Use an environment with the pymupdf module.")
    pages = []
    for role, path in (("source", args.source), ("target", args.target)):
        try:
            pages.append(inspect_pdf(pymupdf, path))
        except (OSError, RuntimeError, ValueError, pymupdf.FileDataError):
            parser.error(f"Cannot inspect {role}. Check PDF format, password and path.")
    report, status = compare(*pages, args.preserve_layout)
    print(json.dumps(report, indent=2))
    return status


if __name__ == "__main__":
    sys.exit(main())
