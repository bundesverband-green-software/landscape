#!/usr/bin/env python3
"""Sync badges/ and the two badge lists with the subcategories in data.yml.

Expected state (MAINTAINING.md, section Categories):

- one SVG in badges/ per unique subcategory name, filename = the logo slug
  of the name alone (parent category dropped, so a name used twice shares
  one file)
- one line in BADGES.md (raw.githubusercontent URL) and one in
  BADGES_SHIELDS_IO.md (shields.io URL) per unique subcategory, both lists
  in data.yml order

--check reports what is out of sync and exits 1 if anything is.
--write downloads a badge that is missing or still announces an old name
from the same shields.io URL the lists use (its render is byte-identical
to the committed files) and regenerates both lists. It needs network. It never renames or deletes files: a renamed
subcategory still needs `git mv badges/old.svg badges/<new-slug>.svg` by
hand, an orphan is reported for manual removal.

Usage:
    python3 badges_sync.py            # check only
    python3 badges_sync.py --write    # fetch missing badges, rewrite lists
"""

import argparse
import html
import re
import sys
import urllib.request
from pathlib import Path
from urllib.parse import quote

import yaml

REPO = Path(__file__).resolve().parents[4]
DATA = REPO / "data.yml"
BADGES = REPO / "badges"
LISTS = (
    REPO / "BADGES.md",
    REPO / "BADGES_SHIELDS_IO.md",
)

LABEL = "Green Software Landscape"
LANDSCAPE_URL = "https://landscape.bundesverband-green-software.de"
GITHUB_RAW = (
    "https://raw.githubusercontent.com/bundesverband-green-software/landscape"
    "/refs/heads/main/badges/{slug}.svg"
)
SHIELDS = (
    "https://img.shields.io/badge/"
    + quote(LABEL)
    + "-{msg}-grey?labelColor=rgb%283%2C150%2C69%29"
)

LINE_RE = re.compile(r"^- \[!\[(?P<alt>.*)\]\((?P<url>[^)]+)\)\]\([^)]+\)$")


def slug(name):
    """Logo slug, same rule as add-logo's generate_logo.py slugify()."""
    s = name.encode("ascii", "ignore").decode().strip().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def shields_message(name):
    # shields.io escaping: dashes and underscores doubled, then URL-quoted.
    return quote(name.replace("-", "--").replace("_", "__"))


def fetch_badge_svg(name):
    """The badge bytes, straight from the renderer that owns the format."""
    url = SHIELDS.format(msg=shields_message(name))
    # shields.io 403s the default Python user-agent; name the script instead.
    request = urllib.request.Request(url, headers={"User-Agent": "badges_sync.py"})
    try:
        with urllib.request.urlopen(request) as response:
            return response.read()
    except OSError as e:
        sys.exit(f"error: fetching {url}: {e}")


# --- expected state -----------------------------------------------------------


def subcategories():
    """Subcategory names in data.yml order, duplicates kept for order checks."""
    data = yaml.safe_load(DATA.read_text())
    names = []
    for category in data["categories"]:
        for sub in category.get("subcategories", []):
            names.append(sub["name"])
    return names


def expected_list_lines(unique_names):
    lines = []
    for name in unique_names:
        s = slug(name)
        github = f"- [![{name}]({GITHUB_RAW.format(slug=s)})]({LANDSCAPE_URL})"
        shields = (
            f"- [![{name}]({SHIELDS.format(msg=shields_message(name))})]"
            f"({LANDSCAPE_URL})"
        )
        lines.append((github, shields))
    return lines


def badge_name(path):
    """The subcategory name an SVG's <title> announces, or None."""
    m = re.search(r"<title>[^:]*: (.*)</title>", path.read_text())
    return html.unescape(m.group(1)) if m else None


def slug_clashes(unique_names):
    """Distinct names competing for one filename — a shared file is only
    legitimate for repeated identical names."""
    by_slug = {}
    for name in unique_names:
        if slug(name):
            by_slug.setdefault(slug(name), []).append(name)
    return {s: ns for s, ns in by_slug.items() if len(ns) > 1}


# --- check --------------------------------------------------------------------


def check():
    problems = []

    names = subcategories()
    unique = list(dict.fromkeys(names))

    for s, clashing in sorted(slug_clashes(unique).items()):
        problems.append(
            f"slug collision: {' / '.join(clashing)} all map to {s}.svg — "
            f"only identical names may share a file; rename one subcategory"
        )
    for name in unique:
        if not slug(name):
            problems.append(
                f"{name}: name has no ASCII letters, no badge filename possible"
            )

    expected_slugs = {name: slug(name) for name in unique if slug(name)}
    files = sorted(p.name for p in BADGES.glob("*.svg"))
    orphans = [
        f for f in files
        if f.removesuffix(".svg") not in expected_slugs.values()
    ]

    # A missing file under the computed slug may exist under an old slug
    # (subcategory renamed after the slug algorithm last ran).
    titles = {}
    for f in orphans:
        shown = badge_name(BADGES / f)
        if shown:
            titles[shown] = f

    hinted = set()
    for name, s in expected_slugs.items():
        fname = f"{s}.svg"
        if fname not in files:
            if name in titles:
                hinted.add(titles[name])
                problems.append(
                    f"{name}: no badges/{fname}, but badges/{titles[name]} carries "
                    f"this name — rename it (git mv) and keep the <title>/aria-label"
                )
            else:
                problems.append(f"{name}: no badges/{fname} (--write creates it)")
            continue
        shown = badge_name(BADGES / fname)
        if shown != name:
            problems.append(
                f"badges/{fname} announces {shown!r}, expected {name!r} "
                f"(--write refetches it)"
            )

    for f in orphans:
        if f not in hinted:
            problems.append(f"badges/{f}: no subcategory with this name (remove by hand)")

    expected_block = expected_list_lines([n for n in unique if slug(n)])
    for path, col in zip(LISTS, (0, 1)):
        actual = [
            l for l in path.read_text().splitlines() if LINE_RE.match(l)
        ]
        expected_lines = [l[col] for l in expected_block]
        expected_set = set(expected_lines)
        missing = [l for l in expected_lines if l not in actual]
        unexpected = [l for l in actual if l not in expected_set]
        if missing:
            alts = [re.search(r"\[!\[(.*?)\]", l).group(1) for l in missing]
            problems.append(
                f"{path.name}: missing or wrong line for: {', '.join(alts)}"
            )
        if unexpected:
            alts = [re.search(r"\[!\[(.*?)\]", l).group(1) for l in unexpected]
            problems.append(
                f"{path.name}: stale or unknown lines: {', '.join(alts)}"
            )
        # Order of the lines that do belong, compared to data.yml order.
        actual_set = set(actual)
        present = [l for l in actual if l in expected_set]
        if present != [l for l in expected_lines if l in actual_set]:
            problems.append(f"{path.name}: order does not follow data.yml")

    return problems


# --- write --------------------------------------------------------------------


def create_missing_badges(unique_names):
    """Fetch badges that are missing or still announce an old name."""
    fetched = []
    for name in unique_names:
        target = BADGES / f"{slug(name)}.svg"
        if target.exists() and badge_name(target) == name:
            continue
        refetch = target.exists()
        target.write_bytes(fetch_badge_svg(name))
        fetched.append((target.name, refetch))
    return fetched


def rewrite_list(path, expected_lines):
    """Replace the badge bullets with the expected block, keeping other lines."""
    text_lines = path.read_text().splitlines()
    idxs = [i for i, line in enumerate(text_lines) if LINE_RE.match(line)]
    if not idxs:
        text_lines += expected_lines  # file with no badges yet
    else:
        first, last = idxs[0], idxs[-1]
        if any(not LINE_RE.match(text_lines[i]) for i in range(first, last + 1)):
            sys.exit(
                f"error: {path.name} mixes badge lines with other content "
                f"between lines {first + 1} and {last + 1}; fix by hand"
            )
        text_lines[first:last + 1] = expected_lines
    path.write_text("\n".join(text_lines) + "\n")


def write():
    names = subcategories()
    unique = list(dict.fromkeys(names))
    for s, clashing in sorted(slug_clashes(unique).items()):
        sys.exit(
            f"error: {' / '.join(clashing)} all map to {s}.svg — only identical "
            f"names may share a file; fix data.yml first"
        )
    for name in unique:
        if not slug(name):
            sys.exit(f"error: {name}: name has no ASCII letters, no badge filename")

    expected = expected_list_lines(unique)

    for fname, refetch in create_missing_badges(unique):
        verb = "refetched" if refetch else "created"
        print(f"{verb} badges/{fname}")
    for path, col in zip(LISTS, (0, 1)):
        rewrite_list(path, [line[col] for line in expected])

    expected_slugs = {slug(n) for n in unique}
    for p in sorted(BADGES.glob("*.svg")):
        if p.stem not in expected_slugs:
            print(f"orphan badges/{p.name} left in place — remove by hand")
    print("lists rewritten; review with git diff")


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--check", action="store_true",
        help="report staleness only; the default when --write is absent",
    )
    parser.add_argument(
        "--write", action="store_true",
        help="fetch missing badges and rewrite both lists",
    )
    args = parser.parse_args()
    if args.write:
        write()
        return
    problems = check()
    if problems:
        print("\n".join(problems))
        print(f"{len(problems)} problem(s) — run with --write where noted")
        sys.exit(1)
    print("badges in sync with data.yml")


if __name__ == "__main__":
    main()
