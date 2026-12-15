"""Check exact relative paths in a final ZIP or folder without extracting files."""
import argparse
from collections import Counter
import json
import os
from pathlib import Path, PurePosixPath, PureWindowsPath
import stat
import sys
from zipfile import BadZipFile, ZipFile


def inspect_package(path):
    if path.is_dir():
        def fail(error):
            raise error
        for root, dirs, files in os.walk(path, onerror=fail, followlinks=False):
            base = Path(root)
            for item in list(dirs):
                child = base / item
                if child.is_symlink() or getattr(child, "is_junction", lambda: False)():
                    dirs.remove(item)
                    yield child.relative_to(path).as_posix(), None
            for item in files:
                child = base / item
                meta = child.lstat()
                size = meta.st_size if stat.S_ISREG(meta.st_mode) else None
                yield child.relative_to(path).as_posix(), size
    else:
        with ZipFile(path) as archive:
            for entry in archive.infolist():
                if entry.is_dir():
                    continue
                mode = entry.external_attr >> 16
                ordinary = stat.S_IFMT(mode) in (0, stat.S_IFREG)
                yield entry.filename, entry.file_size if ordinary and not entry.flag_bits & 1 else None


def inspect_required(entries, required, listing=False, *, exact=False):
    if exact and not required:
        raise ValueError("--exact needs at least one --require path.")
    counts = Counter(name for name, _ in entries)
    sizes = dict(entries)
    expected = set(required)
    # Retain the empty and unverified status of misplaced candidates too.
    empty = {name for name, size in entries if size == 0}
    unknown = {name for name, size in entries if size is None}
    report = {"entries": len(entries), "missing": [], "empty": [], "duplicates": [],
              "unverified": [], "possible_matches": {}}
    if exact:
        report["unexpected"] = sorted(set(counts) - expected)
    for wanted in dict.fromkeys(required):
        if (not wanted.strip() or PureWindowsPath(wanted).drive or "\\" in wanted
                or any(part in ("", ".", "..") for part in wanted.split("/"))):
            raise ValueError("Use exact relative paths with / separators.")
        if not counts[wanted]:
            report["missing"].append(wanted)
            near = sorted(n for n in counts
                          if PurePosixPath(n.replace("\\", "/")).name.casefold() ==
                          PurePosixPath(wanted).name.casefold())
            if near:
                report["possible_matches"][wanted] = near
                for name in near:
                    issues = [issue for issue, found in (
                        ("duplicate", counts[name] > 1), ("empty", name in empty),
                        ("unverified", name in unknown)) if found]
                    if issues:
                        report.setdefault("match_issues", {})[name] = issues
        elif counts[wanted] > 1:
            report["duplicates"].append(wanted)
        elif sizes[wanted] is None:
            report["unverified"].append(wanted)
        elif sizes[wanted] == 0:
            report["empty"].append(wanted)
    if listing:
        report["files"] = sorted(name for name, _ in entries)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package", type=Path)
    parser.add_argument("--require", action="append", default=[], metavar="RELATIVE_PATH")
    parser.add_argument("--list", action="store_true", help="Include local filenames in output.")
    parser.add_argument("--exact", action="store_true",
                        help="Also flag files outside an explicitly exhaustive --require list.")
    args = parser.parse_args()
    try:
        report = inspect_required(list(inspect_package(args.package)), args.require,
                                  args.list, exact=args.exact)
    except (OSError, ValueError, BadZipFile, NotImplementedError) as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2))
    return int(any(report.get(key) for key in
                   ("missing", "empty", "duplicates", "unverified", "unexpected")))


if __name__ == "__main__":
    sys.exit(main())
