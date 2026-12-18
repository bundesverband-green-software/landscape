# AGENTS.md — Green Software Landscape

Tool landscape of the Bundesverband Green Software (<https://landscape.bundesverband-green-software.de>). No application code: the CNCF [landscape2](https://github.com/cncf/landscape2) generates the site from three YAML files and `logos/`.

## Where rules live

- [CONTRIBUTING.md](CONTRIBUTING.md) — contributor-facing rules: prerequisites and methodology requirement, tool entry fields, categories, logos, badges, PR conventions, validation commands.
- [MAINTAINING.md](MAINTAINING.md) — working-group rules: admitting tools, review and merge, category taxonomy, landscape2 pinning.
- `.agents/skills/*/SKILL.md` — per-task procedures: adding a tool, fixing a logo, syncing badges, checking links.

## Source of truth

| File           | Purpose                                                                                    |
|----------------|--------------------------------------------------------------------------------------------|
| `data.yml`     | All tools + the category tree. The file you touch most.                                     |
| `settings.yml` | Site config: colors, `groups:` (which categories count as measurement vs optimization), featured items, header/footer links. |
| `guide.yml`    | In-site guide text, mixed German and English.                                              |
| `logos/`       | Tool logos and their naming and placement rules (`CONTRIBUTING.md#logos`).                  |
| `badges/`      | Category badges, one per subcategory; `BADGES.md` and `BADGES_SHIELDS_IO.md` link them.     |

`build/` and `cache/` are generated from these. `.github/workflows/deploy.yaml` builds and deploys to GitHub Pages on push to `main`.

## Editing data.yml

- Field rules: `CONTRIBUTING.md#tool-entries`. Categories and `second_path`: `CONTRIBUTING.md#categories` (a tool appears in at most 2 categories total).
- A subcategory's items include entries whose `second_path` names it, so read both before stating what a subcategory holds.
- Indentation is 2-space steps matching the neighbouring entry; multi-line descriptions use the `|` block scalar.
- Gotcha: a new top-level category also needs a `groups:` entry in `settings.yml`, or it does not render on the site.
- Before finishing any YAML change, run the three `landscape2 validate` commands in `CONTRIBUTING.md#validation` and verify every `logo:` references an existing file under `logos/`; `validate` does not check logo files.
- A subcategory added, renamed, moved or dropped: run the badges skill (`.agents/skills/badges/SKILL.md`).

## Conventions

- `description` fields and docs are English; `guide.yml` mixes German and English — match the file you edit.
- Work goes out as a branch plus PR: never commit on `main`, even locally. PR conventions: `CONTRIBUTING.md#pull-requests` (the PR template fits a new-tool PR only; an issue-fixing PR ends with `Closes #<issue>`).
- For a tool whose authors submitted it, check the prerequisites and methodology requirement (`CONTRIBUTING.md`) before an entry goes in. For a tool the working group adds on its own initiative, the test is whether it fills a hole in the tree (`MAINTAINING.md#admitting-a-tool`).
- Never guess `license` or `project`; flag uncertainty. A skill run ends with a "Needs human decision" list — do not silently resolve it.
- Local build and serve: see `## Local usage` in `CONTRIBUTING.md`.
