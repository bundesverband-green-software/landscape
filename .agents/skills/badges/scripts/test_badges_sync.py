#!/usr/bin/env python3
"""Assert-based checks for the slug, list and write decisions in badges_sync.py.

Run from the repo root:
    uv run --with pyyaml python \
      .agents/skills/badges/scripts/test_badges_sync.py
"""

import re
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import badges_sync as bs  # noqa: E402

STUB_SVG = "<svg><title>Green Software Landscape: {name}</title></svg>"


def alts_of(path):
    return [
        re.search(r"\[!\[(.*?)\]", l).group(1)
        for l in path.read_text().splitlines()
        if l.startswith("- [![")
    ]


def test_slug():
    cases = [
        ("Bare-Metal & Host Level", "bare-metal-host-level"),
        ("CO2.js", "co2-js"),
        ("IT Emission Factors", "it-emission-factors"),
        ("Kubernetes", "kubernetes"),
        ("Müller", "mller"),  # non-ASCII dropped, as generate_logo.py does
        ("能源", ""),  # no ASCII letters: no filename, reported as a problem
    ]
    for name, want in cases:
        assert bs.slug(name) == want, name


def test_shields_message():
    assert (
        bs.shields_message("Bare-Metal & Host Level")
        == "Bare--Metal%20%26%20Host%20Level"
    )
    kubernetes_url = bs.SHIELDS.format(msg=bs.shields_message("Kubernetes"))
    # The list line's URL is the badge's source; it must render this name.
    assert kubernetes_url.endswith(
        "/Green%20Software%20Landscape-Kubernetes-grey?labelColor=rgb%283%2C150%2C69%29"
    )


def yaml_dump(categories):
    out = ["categories:"]
    for c in categories:
        out.append(f"  - name: {c['name']}")
        out.append("    subcategories:")
        for s in c.get("subcategories", []):
            out.append(f"      - name: {s['name']}")
            out.append("        items: []")
    return "\n".join(out) + "\n"


def fixture(tmp, categories):
    """A minimal repo-shaped tree: data.yml, one badge per name, both lists."""
    root = Path(tmp)
    subs = [s["name"] for c in categories for s in c.get("subcategories", [])]
    names = list(dict.fromkeys(subs))
    (root / "badges").mkdir(parents=True)
    for name in names:
        (root / "badges" / f"{bs.slug(name)}.svg").write_text(
            STUB_SVG.format(name=name)
        )
    lines = bs.expected_list_lines(names)
    (root / "data.yml").write_text(yaml_dump(categories))
    (root / "BADGES.md").write_text("\n".join(l[0] for l in lines) + "\n")
    (root / "BADGES_SHIELDS_IO.md").write_text("\n".join(l[1] for l in lines) + "\n")
    return root


def patch(root):
    bs.DATA = root / "data.yml"
    bs.BADGES = root / "badges"
    bs.LISTS = (root / "BADGES.md", root / "BADGES_SHIELDS_IO.md")


BASE = [
    {"name": "Cat One", "subcategories": [{"name": "Alpha Tool"}, {"name": "Beta & Co"}]},
    {"name": "Cat Two", "subcategories": [{"name": "Gamma"}]},
]


def test_in_sync():
    with tempfile.TemporaryDirectory() as tmp:
        patch(fixture(tmp, BASE))
        assert bs.check() == []


def test_shared_name_listed_once():
    shared = BASE + [
        {"name": "Cat Three", "subcategories": [{"name": "Gamma"}, {"name": "Delta"}]}
    ]
    with tempfile.TemporaryDirectory() as tmp:
        root = fixture(tmp, shared)
        patch(root)
        assert bs.check() == []
        assert alts_of(root / "BADGES.md") == ["Alpha Tool", "Beta & Co", "Gamma", "Delta"]


def test_detects_staleness():
    with tempfile.TemporaryDirectory() as tmp:
        root = fixture(tmp, BASE)
        patch(root)
        # new subcategory, nothing done yet
        bs.DATA.write_text(
            bs.DATA.read_text().replace(
                "      - name: Gamma", "      - name: Gamma\n      - name: New One"
            )
        )
        problems = "\n".join(bs.check())
        assert "New One: no badges/new-one.svg" in problems
        assert "missing or wrong line for: New One" in problems
        # wrong order in one list
        lines = (root / "BADGES.md").read_text().splitlines()
        (root / "BADGES.md").write_text("\n".join([lines[1], lines[0], lines[2]]) + "\n")
        assert any("order does not follow data.yml" in p for p in bs.check())
        # orphan file
        (root / "badges" / "dropped.svg").write_text("x")
        assert any("dropped.svg" in p for p in bs.check())
        # a stale URL inside an otherwise right line fails the check
        lines = [
            l.replace("alpha-tool.svg", "missing.svg") if "alpha-tool.svg" in l else l
            for l in (root / "BADGES.md").read_text().splitlines()
        ]
        (root / "BADGES.md").write_text("\n".join(lines) + "\n")
        problems = "\n".join(bs.check())
        assert "missing or wrong line for: Alpha Tool" in problems
        assert "stale or unknown lines" in problems


def test_rename_badge_content_follows_name():
    # A renamed subcategory's file still announces the old name; --check
    # flags it and --write refetches, with and without a slug change.
    for old, new in (("Alpha Tool", "alpha tool"), ("Alpha Tool", "Alpha Toolkit")):
        with tempfile.TemporaryDirectory() as tmp:
            root = fixture(tmp, BASE)
            patch(root)
            bs.DATA.write_text(bs.DATA.read_text().replace(old, new))
            # slug-changing rename: the file was moved by hand, title stale
            target = root / "badges" / f"{bs.slug(new)}.svg"
            if target.name != "alpha-tool.svg":
                (root / "badges" / "alpha-tool.svg").rename(target)
            problems = "\n".join(bs.check())
            assert f"announces 'Alpha Tool', expected '{new}'" in problems, old
            bs.fetch_badge_svg = lambda name: STUB_SVG.format(name=name).encode()
            bs.write()
            assert bs.check() == []
            assert STUB_SVG.format(name=new) == target.read_text()


def test_write_creates_badge_and_rewrites_lists():
    with tempfile.TemporaryDirectory() as tmp:
        root = fixture(tmp, BASE)
        patch(root)
        fetched = []
        bs.fetch_badge_svg = (
            lambda name: (fetched.append(name), STUB_SVG.format(name=name).encode())[1]
        )
        bs.DATA.write_text(
            bs.DATA.read_text().replace(
                "      - name: Gamma", "      - name: Gamma\n      - name: New One"
            )
        )
        (root / "BADGES.md").write_text("")  # even an emptied list is rebuilt
        bs.write()
        assert fetched == ["New One"]  # existing badges are never re-fetched
        assert (root / "badges" / "new-one.svg").read_text() == STUB_SVG.format(name="New One")
        assert bs.check() == []
        assert alts_of(root / "BADGES_SHIELDS_IO.md") == [
            "Alpha Tool", "Beta & Co", "Gamma", "New One"
        ]


def test_rename_hint():
    # A missing slug with an orphan file carrying the name points at git mv,
    # instead of suggesting --write would fetch a duplicate badge.
    with tempfile.TemporaryDirectory() as tmp:
        root = fixture(tmp, BASE)
        patch(root)
        (root / "badges" / "alpha-tool.svg").rename(root / "badges" / "alpha-tool-old.svg")
        problems = "\n".join(bs.check())
        assert "no badges/alpha-tool.svg, but badges/alpha-tool-old.svg carries" in problems
        assert "rename it" in problems
        # the hinted file must not also be told to be removed
        assert "remove by hand" not in problems


def test_slug_collision():
    with tempfile.TemporaryDirectory() as tmp:
        root = fixture(tmp, BASE)
        patch(root)
        bs.DATA.write_text(
            bs.DATA.read_text().replace(
                "      - name: Gamma", "      - name: Gamma\n      - name: CO2/js"
            ).replace("Alpha Tool", "CO2.js")
        )
        # fixture badge/list lines no longer match either; collision stands alone
        problems = "\n".join(bs.check())
        assert "slug collision: CO2.js / CO2/js all map to co2-js.svg" in problems
        try:
            bs.write()
            raise AssertionError("expected SystemExit")
        except SystemExit:
            pass


def test_empty_slug_reported():
    with tempfile.TemporaryDirectory() as tmp:
        root = fixture(tmp, BASE)
        patch(root)
        bs.DATA.write_text(
            bs.DATA.read_text().replace("      - name: Gamma", "      - name: 能源")
        )
        problems = "\n".join(bs.check())
        assert "能源: name has no ASCII letters" in problems


def test_write_refuses_mixed_list():
    with tempfile.TemporaryDirectory() as tmp:
        root = fixture(tmp, BASE)
        patch(root)
        bs.fetch_badge_svg = lambda name: STUB_SVG.format(name=name).encode()
        lines = (root / "BADGES.md").read_text().splitlines()
        lines.insert(1, "Some prose line")
        (root / "BADGES.md").write_text("\n".join(lines) + "\n")
        try:
            bs.write()
            raise AssertionError("expected SystemExit")
        except SystemExit:
            pass
        assert "Some prose line" in (root / "BADGES.md").read_text()  # prose survives


def test_write_keeps_orphan():
    with tempfile.TemporaryDirectory() as tmp:
        root = fixture(tmp, BASE)
        patch(root)
        bs.fetch_badge_svg = lambda name: STUB_SVG.format(name=name).encode()
        (root / "badges" / "dropped.svg").write_text("x")
        bs.write()
        assert (root / "badges" / "dropped.svg").exists()
        assert bs.check()  # still reported


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            print(f"{name} ok")
    print("all tests pass")
