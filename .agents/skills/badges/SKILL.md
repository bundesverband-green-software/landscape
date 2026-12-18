---
name: badges
description: Sync the category badges with data.yml. Use when a subcategory in data.yml is added, renamed, dropped or moved, or when asked to check the badges.
---

# Sync the badges

`badges/`, `BADGES.md` and `BADGES_SHIELDS_IO.md` are derived from the subcategory names in `data.yml`:

- one SVG per unique subcategory name, filename = the name's slug alone (parent category dropped, so a name used twice shares one file, listed once)
- top-level categories have no badge
- both lists follow `data.yml` order

Nothing in the build keeps them true, so the script is the check:

```sh
uv run --with pyyaml python .agents/skills/badges/scripts/badges_sync.py
```

Exit `0` means in sync. Exit `1` prints what is stale: a missing badge file, a missing line in either list, lists out of `data.yml` order, or orphan files.

## After a subcategory change in data.yml

1. Run the script, then fix what only a hand can do right:
   - renamed subcategory — `git mv badges/<old-slug>.svg badges/<new-slug>.svg`; the script computes the slug but renames stay manual, so file history survives. A rename that keeps the slug (only punctuation changed) needs no move.
   - dropped subcategory — `git rm badges/<slug>.svg` after confirming no other subcategory shares the name.
2. Apply what the script can do:

   ```sh
   uv run --with pyyaml python .agents/skills/badges/scripts/badges_sync.py --write
   ```

   It fetches badges that are missing or still announce an old name from the shields.io URL in `BADGES_SHIELDS_IO.md` — byte-identical to the committed files, needs network — and regenerates both lists in `data.yml` order. The lists are regenerated wholesale: hand edits to badge lines do not survive, so to change list order, move the subcategory in `data.yml`. Orphans are reported and left in place.
3. Review with `git diff`, then re-run without `--write`. Done when it exits `0`.
