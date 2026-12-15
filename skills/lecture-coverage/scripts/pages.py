"""Account for inclusive, one-based page spans in a study guide."""
import argparse
import json
import sys
from pathlib import Path


def unique_fields(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f"Duplicate field or source {key!r}")
        obj[key] = value
    return obj


def initialize(paths):
    try:
        from pypdf import PdfReader
    except ImportError:
        PdfReader = None
        try:
            import pymupdf
        except ImportError:
            raise ValueError("Supply verified counts manually or use pypdf or PyMuPDF.") from None
    sources = {}
    for path in paths:
        if path.name in sources:
            raise ValueError("Duplicate filename. Give the sources unique IDs manually.")
        if PdfReader:
            with path.open("rb") as source:
                reader = PdfReader(source)
                if reader.is_encrypted:
                    raise ValueError("An input is locked. Supply its verified page count manually.")
                size = len(reader.pages)
        else:
            with pymupdf.open(str(path)) as doc:
                if not doc.is_pdf or doc.needs_pass:
                    raise ValueError("Expected readable PDFs.")
                size = doc.page_count
        if size < 1:
            raise ValueError("Empty document.")
        sources[path.name] = size
    return {"sources": sources, "spans": [], "questions": []}


def nonempty(value):
    return isinstance(value, str) and value.strip()


def pending_questions(plan):
    """Keep learner questions independent of how a page is accounted for."""
    rows = plan.get("questions", [])
    if not isinstance(rows, list):
        raise ValueError("questions must be a list.")
    questions = []
    for i, row in enumerate(rows, 1):
        if not isinstance(row, dict):
            raise ValueError(f"Question {i} must be an object.")
        name, page, text = row.get("source"), row.get("page"), row.get("question")
        if not nonempty(name) or name not in plan["sources"]:
            raise ValueError(f"Unknown source in question {i}.")
        if type(page) is not int or not 1 <= page <= plan["sources"][name]:
            raise ValueError(f"Invalid page in question {i}.")
        if not nonempty(text):
            raise ValueError(f"Provide text for question {i}.")
        questions.append({"source": name, "page": page, "question": text})
    return questions


def account(plan):
    if not isinstance(plan, dict) or not isinstance(plan.get("sources"), dict) or not plan["sources"]:
        raise ValueError("Declare one or more source IDs and page counts.")
    if not isinstance(plan.get("spans"), list):
        raise ValueError("spans must be a list.")
    books = {}
    for name, size in plan["sources"].items():
        if not nonempty(name) or type(size) is not int or size < 1:
            raise ValueError("Use nonblank IDs and positive integer page counts.")
        books[name] = []
    statuses = ("mapped", "skip", "open")
    for i, row in enumerate(plan["spans"], 1):
        if not isinstance(row, dict) or not nonempty(row.get("source")) or row["source"] not in books:
            raise ValueError(f"Unknown source in span {i}.")
        name = row["source"]
        start, end = row.get("first"), row.get("last")
        if type(start) is not int or type(end) is not int or not 1 <= start <= end <= plan["sources"][name]:
            raise ValueError(f"Invalid page range in span {i}.")
        if row.get("status") not in statuses or not nonempty(row.get("note")):
            raise ValueError(f"Provide a valid status and evidence or reason for span {i}.")
        books[name].append((start, end, row["status"], row["note"]))
    totals = dict.fromkeys((*statuses, "gap"), 0)
    unresolved = []
    by_source = {}
    for name, entries in books.items():
        counts = dict.fromkeys(totals, 0)
        cursor = 1
        for start, end, status, note in sorted(entries) + [(plan["sources"][name] + 1, plan["sources"][name], "end", "")]:
            if start < cursor:
                raise ValueError(f"Overlapping spans in {name}, page {start}.")
            if start > cursor:
                counts["gap"] += start - cursor
                unresolved.append({"source": name, "first": cursor, "last": start - 1, "status": "gap"})
            if status == "end":
                break
            counts[status] += end - start + 1
            if status == "open":
                unresolved.append({"source": name, "first": start, "last": end, "status": status, "note": note})
            cursor = end + 1
        by_source[name] = counts
        for status, count in counts.items():
            totals[status] += count
    return {"pages": sum(totals.values()), "counts": totals, "by_source": by_source,
            "unresolved": unresolved,
            "questions": pending_questions(plan)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="command", required=True)
    subs.add_parser("init").add_argument("pdf", type=Path, nargs="+")
    subs.add_parser("check").add_argument("plan", type=Path)
    args = parser.parse_args()
    try:
        if args.command == "init":
            result = initialize(args.pdf)
        else:
            data = json.loads(args.plan.read_bytes(), object_pairs_hook=unique_fields)
            result = account(data)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    except Exception as error:
        if args.command != "init":
            raise
        parser.error(f"Could not count PDF pages ({type(error).__name__}). Verify the file or enter counts manually.")
    print(json.dumps(result, indent=2))
    return int(bool(result.get("unresolved") or result.get("questions")))


if __name__ == "__main__":
    sys.exit(main())
