#!/usr/bin/env python3
"""Assert-based checks for the pass/fail and rewrite decisions in check_links.py.

Run from the repo root:
    uv run --with requests --with pyyaml python \
      .agents/skills/check-links/scripts/test_check_links.py
"""

import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_links as cl  # noqa: E402


def test_classify():
    """(url, status, final, error, challenge) -> bucket."""
    cases = [
        (("https://example.test/a", 200, "https://example.test/a", None, False), "ok"),
        (("https://example.test/a", 200, "https://other.test/b", None, False), "redirect"),
        (("http://example.test", 200, "https://example.test/", None, False), "redirect"),
        (("http://example.test/a", 200, "http://example.test/a", None, False), "suspect"),
        (("https://example.test/a", 404, "https://example.test/a", None, False), "broken"),
        (("https://example.test/a", 410, "https://example.test/a", None, False), "broken"),
        (("https://example.test/a", 403, "https://example.test/a", None, False), "suspect"),
        (("https://example.test/a", 503, "https://example.test/a", None, False), "suspect"),
        (("https://example.test/a", 403, "https://example.test/a", None, True), "challenge"),
        (("https://example.test/a", None, None, "dns", False), "broken"),
        (("https://example.test/a", None, None, "too many redirects", False), "broken"),
        (("https://example.test/a", None, None, "network error", False), "suspect"),
    ]
    for args, expected in cases:
        got = cl.classify(*args)
        assert got == expected, f"{args} -> {got}, expected {expected}"


def test_redirect_ignore_reason():
    """None means the redirect is written, a string means it is ignored."""
    cases = [
        (("https://example.test/a", "https://example.test/a/"), "cosmetic"),
        (("https://example.test/a", "https://www.example.test/a"), "cosmetic"),
        (("https://example.test/en/docs", "https://example.test/docs"), "locale"),
        (("https://example.test/solution", "https://example.test/pt-BR/solution"), "locale"),
        (("https://example.test/a", "http://example.test/a"), "downgrade"),
        (("http://example.test", "https://example.test/"), None),
        (("http://example.test/a", "https://example.test/a"), None),
        (("https://example.test/go/docs", "https://example.test/docs"), None),
        (("https://example.test/old", "https://other.test/new"), None),
        (("https://doi.org/10.1002/advs.202100707",
          "https://advanced.onlinelibrary.wiley.com/doi/10.1002/advs.202100707"),
         "persistent identifier"),
        (("https://www.doi.org/10.1007/978-3-030-45237-7_8",
          "https://link.springer.com/chapter/10.1007/978-3-030-45237-7_8"),
         "persistent identifier"),
        (("https://dx.doi.org/10.1/x", "https://other.test/x"), "persistent identifier"),
        (("https://hdl.handle.net/1234/5678", "https://other.test/5678"),
         "persistent identifier"),
        (("https://example.test/doi.org/10.1/x", "https://other.test/x"), None),
    ]
    for args, expected in cases:
        got = cl.redirect_ignore_reason(*args)
        assert got == expected, f"{args} -> {got}, expected {expected}"


def test_rewrite():
    text = (
        "    homepage_url: https://old\n"
        "    extra:\n"
        "      blog_url: https://keep\n"
        "      documentation_url: https://docs\n"
    )
    new, changed = cl.rewrite(text, {"https://old": "https://new",
                                     "https://docs": "https://docs-new"})
    assert changed == 2, changed
    assert "homepage_url: https://new" in new, new
    assert "blog_url: https://keep" in new, new
    assert "documentation_url: https://docs-new" in new, new


def test_load_owners_fields():
    """blog_url and documentation_url live under `extra`, not at top level."""
    data = """categories:
  - category: c
    subcategories:
      - subcategory: s
        items:
          - name: Tool
            homepage_url: https://home.test
            repo_url: https://repo.test
            blog: https://stray.test
            extra:
              blog_url: https://blog.test
              documentation_url: https://docs.test
"""
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "data.yml"
        path.write_text(data)
        owners = cl.load_owners(path)
    assert owners == {
        "https://home.test": ["Tool (homepage_url)"],
        "https://repo.test": ["Tool (repo_url)"],
        "https://blog.test": ["Tool (blog_url)"],
        "https://docs.test": ["Tool (documentation_url)"],
    }, owners


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            print(f"ok  {name}")
    print("all checks passed")
