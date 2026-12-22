# AGENTS.md — Green Software Landscape

Tool landscape of the Bundesverband Green Software (<https://landscape.bundesverband-green-software.de>). No application code: the CNCF [landscape2](https://github.com/cncf/landscape2) generates the site from three YAML files and `logos/`. Per-task procedures — adding a tool, fixing a logo, checking links — live in `.agents/skills/*/SKILL.md`.

## Source of truth

| File           | Purpose                                                                                    |
|----------------|--------------------------------------------------------------------------------------------|
| `data.yml`     | All tools + the category tree. The file you touch most.                                     |
| `settings.yml` | Site config: colors, `groups:` (which categories count as measurement vs optimization), featured items, header/footer links. |
| `guide.yml`    | In-site guide text, mixed German and English.                                               |
| `logos/`       | Tool logos, see below.                                                                      |
| `badges/`      | Category badges, one per subcategory; `BADGES.md` and `BADGES_SHIELDS_IO.md` link them, see below. |

`build/` and `cache/` are generated from these. `.github/workflows/deploy.yaml` builds and deploys to GitHub Pages on push to `main`.

## Tool entries (`data.yml`)

An item is an `- item:` block inside a subcategory's `items:`. Every tool lives in exactly one category; `second_path` lists the other places it appears. A subcategory's items include entries whose `second_path` names it, so read both before stating what a subcategory holds.

Required fields:

```yaml
- item:
  name: Tool Name
  description: One or two short plain-text sentences. No Markdown/HTML.
  homepage_url: https://example.com/
  logo: toolname.svg
```

- `repo_url` — set it whenever the tool has a public repository. Optional only because some tools do not; landscape2 fetches the license from it.
- `extra.blog_url` — optional link to the tool's blog.
- `license` — leave it out; landscape2 fetches it from GitHub. Set it only next to a `repo_url`, to override what GitHub reports (GitHub detects nothing or the wrong license). Landscape2 attaches the field to the item's repository; without a `repo_url` it is silently dropped and never renders, so never set it on a repo-less tool.
- `project` — exactly two values exist. `"archived"` greys the tool out; `"in-active-use-by-members"` means member organizations use it in practice. It is **not** CNCF-style maturity.
- `second_path` — `"Category / Subcategory"` strings; both parts must match names in `data.yml` exactly.
- `extra.documentation_url` — prefer the page that describes the methodology (how metrics are measured/calculated), else the main user docs:
  - current/latest version, not an `archive/` path
  - methodology spread over several pages → the main docs page
  - skip a page that only *claims* a methodology without publishing it

Indentation is 2-space steps matching the neighbouring entry; multi-line descriptions use the `|` block scalar.

Gotcha: a new top-level category also needs a `groups:` entry in `settings.yml`, or it does not render on the site.

## Logos

`logo:` is relative to `logos/` and the file must exist:

- `logos/` — the tool's own logo (SVG preferred; PNG, JPG and WebP accepted)
- `logos/organization/` — the parent organization's logo
- `logos/unofficial/` — generated text-only placeholder

Filenames are lowercase kebab-case, initials and punctuation included (`CO2.js.svg` → `co2-js.svg`).

## Badges

`badges/` holds one shields.io-style SVG per **subcategory name**, linked from `BADGES.md` (raw.githubusercontent URLs) and `BADGES_SHIELDS_IO.md` (equivalent shields.io URLs). Both lists follow the order of `data.yml`.

- Filename is the same lowercase kebab-case slug as a logo, derived from the subcategory name alone: `Bare-Metal & Host Level` → `bare-metal-host-level.svg`.
- The slug drops the parent category, so a name used twice shares one file: `Kubernetes` exists under Infrastructure & Cluster Level and under Optimization, and `badges/kubernetes.svg` serves both, listed once.
- Top-level categories have no badge.
- A new subcategory needs a badge file plus one line in each list; a renamed one needs the file renamed and its line edited in both.

The SVGs are shields.io's flat badge output, each with the label `Green Software Landscape` and a right section sized to its own text. Nothing in the build generates them and landscape2 does not check them, so a tree change leaves them silently stale. After any change to the subcategory names, run the badges skill (`.agents/skills/badges/SKILL.md`): `badges_sync.py --check` fails while anything is stale, `--write` fetches missing or renamed badges and rewrites the lists. The same change also updates two hand-maintained lists that nothing checks: the `categories_measurement` and `categories_optimization` dropdowns in `.github/ISSUE_TEMPLATE/propose_tool_issue_template.yml` (path plus hint, in `data.yml` order), and the category definitions in `guide.yml` (German and English sections).

## Validate before finishing any YAML change

```sh
landscape2 validate data     --data-file data.yml
landscape2 validate settings --settings-file settings.yml
landscape2 validate guide    --guide-file guide.yml
```

Local build and serve: see `## Local usage` in `CONTRIBUTING.md`.

## Conventions

- `description` fields and docs are English; `guide.yml` mixes German and English — match the file you edit.
- Work goes out as a branch plus PR: never commit on `main`, even locally.
- New tools must meet the prerequisites and the methodology requirement in `CONTRIBUTING.md` — check them before an entry goes in, not after.
- The PR template fits a new-tool PR only. Any other PR (link fix, logo, data fix) takes a short body. Keep a new-tool PR short too: answer the template headings briefly, do not repeat a point across sections, and leave out headings that add nothing.
- A PR that an issue reports ends with `Closes #<issue>` on its own last line, so the merge closes the issue.
