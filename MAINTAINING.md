# Maintaining the Green Software Landscape

Working rules of the Arbeitskreis "Tools & Messverfahren" of Bundesverband Green Software for maintaining the landscape. Contributor-facing requirements live in [CONTRIBUTING.md](CONTRIBUTING.md); per-task procedures live in `.agents/skills/*/SKILL.md`.

## Admitting a tool

- **Submitted by its authors:** the four prerequisites and the methodology requirement in [CONTRIBUTING.md](CONTRIBUTING.md#methodology-requirement) are a hard gate. A tool missing one is not admitted.
- **Added on our own initiative:** the question is whether the tool fills a hole in the tree — a subcategory that holds no such tool, a maintained replacement for an entry that died, or a data or method scope that no entry covers. This is a convention for our review, not a README rule; keep it out of the contributor prerequisites.

## Review and merge

- At least one review by a working-group member.
- A PR stays open for one week before merge, so every working-group member had the chance to look at it.
- A PR an agent prepared ends with a "Needs human decision" list; work through it before merging: fetched-logo review (provenance, quality, licensing), undecided candidate URLs, org-logo ambiguity, unclear license or status, missing methodology URL, suspicious category choices.
- All three `landscape2 validate` commands pass (see [CONTRIBUTING.md](CONTRIBUTING.md#validation)), and every `logo:` references an existing file.
- Link check: only `broken` findings (4xx, DNS failure, redirect loop) block a merge. `suspect` and `challenge` never do — bot protection cannot be told apart from a denial. The weekly workflow keeps one rolling issue and edits its body in place, so an update sends no notification.
- A subcategory added, renamed, moved or dropped needs the badge sync (`.agents/skills/badges/SKILL.md`) plus matching updates in `guide.yml` and the issue template category lists before merge.

## Categories

Categories group tools by what is measured: measurement scope or system level, never by artifact type. The Databases category was dropped because it grouped tools by artifact type instead of by what is measured.

- The top-level categories form the level ladder: Device & Process Level, Code, Full-Stack Application, Infrastructure & Cluster Level, Company Footprint.
- A subcategory name says what the tools in it do (profiling and tuning, not only profiling) and never repeats its top-level category's name.
- When a subcategory's scope is not self-explanatory (Public Cloud, Bare-Metal & Host Level, Kubernetes), define it in one sentence in `guide.yml` in both the German and the English section, and keep the matching hint in the issue template dropdowns.
- When the tree changes, check the issue template's category lists and hints against `data.yml`: they drift independently and belong in the same PR.
- Badges: every subcategory name has one badge, with the slug derived from the subcategory name alone. The slug drops the parent category, so a name used twice shares one file, listed once. Top-level categories have no badge. Rename badge files with `git mv` to keep file history; the badges script does not rename files.
- Restructuring: update `settings.yml` `groups:`, every `second_path` that points at a moved or renamed name, `guide.yml` scope definitions and the issue template; then run the badges skill and validate.

## landscape2

- The deploy workflow pins `ghcr.io/cncf/landscape2:v1.2.0` in `.github/workflows/deploy.yaml`; bump it deliberately.
- Upstream gaps go into `LANDSCAPE2_FORK_IDEAS.md`; no ad-hoc post-processing of `build/` beyond a workaround documented there.
- The deploy workflow triggers only on `data.yml`, `settings.yml`, `guide.yml` and `logos/**`, so changing docs does not redeploy the site.
