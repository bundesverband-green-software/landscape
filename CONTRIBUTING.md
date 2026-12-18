# Contributing

Thank you for wanting to improve the Green Software Landscape!

To add a tool, use the issue template from the README, section [Propose a new tool](README.md#propose-a-new-tool). We also accept pull requests that add the tool directly to `data.yml`.

The working group's own review and merge rules are in [MAINTAINING.md](MAINTAINING.md).

Every new tool must meet these prerequisites:

- the project relates to Green Software
- the tool is publicly available and functional (minimum beta status)
- user documentation exists (installation guide, usage instructions, or tutorial)
- methodology documentation explains how metrics are calculated (data sources, key formulas, underlying assumptions)

## Methodology requirement

Methodology is a central criterion for us. You can only assess a tool's results if you can trace how they were measured and calculated.

### What to document

For every metric a tool outputs, its public documentation describes the measurement or calculation approach, the data sources, the key formulas and the underlying assumptions. Complete mathematical formulas are not required, but the basic methodology must be clear. Known limitations belong in the documentation too. A stated gap costs nothing. An unstated one makes the numbers unusable.

### Where to document

Document the methodology anywhere public that we can link, in the current documentation rather than an archived copy. A page that only claims a methodology without publishing it does not count.

### Methodology questions

The [Tool Proposal](https://github.com/bundesverband-green-software/landscape/issues/new?template=propose_tool_issue_template.yml) issue template asks for:

- the metrics the tool outputs
- whether it measures directly or uses a model
- for direct measurement: the hardware, the power meters and the sampling configuration
- for a model-based approach: the source data behind each model
- for carbon emissions: the grid intensity method, market-based or location-based, and the emission scopes covered

An example of a methodology statement that meets these requirements:

> Carbon emissions are calculated as the sum of operational and embodied emissions. The tool uses model-based measurement with CPU utilization as the primary input. Operational emissions combine CPU utilization measurements with energy intensity coefficients from [Cloud Carbon Footprint](https://www.cloudcarbonfootprint.org/docs/methodology#appendix-i-energy-coefficients) and location-based average grid intensity from regional carbon intensity data. Embodied emissions are derived from [BoaviztAPI](https://api.boavizta.org/docs), covering the manufacturing impact of CPU, RAM, and storage components allocated over their expected lifespan. Emission scopes covered: Scope 2 (operational) and Scope 3 (embodied hardware). Current limitations: network infrastructure and peripheral components are not yet included in the calculation.

## Structure

`data.yml` holds all information about the tools and the categories. To add or edit a tool, change only this file. The [landscape2 documentation](https://github.com/cncf/landscape2/blob/main/docs/config/data.yml) explains the available fields.

`settings.yml` defines how the categories split into the two groups, measurement and optimization.

`guide.yml` holds the in-site guide text. Match the language of the section you edit; the file mixes German and English.

### Tool entries

Every entry is an `- item:` block inside a subcategory's `items:`. Required fields are `name`, `description`, `homepage_url` and `logo`. A multi-line `description` uses the `|` block scalar; indentation is 2-space steps matching the neighbouring entry.

- `description` — one or two short plain-text sentences. No Markdown/HTML. Methodology detail belongs in `extra.documentation_url`, not here.
- `homepage_url` — the tool's homepage; the repository URL only if there is no separate homepage.
- `repo_url` — set it whenever the tool has a public repository. Landscape2 fetches the license from it.
- `logo` — relative to `logos/`; the file must exist. See [Logos](#logos).
- `extra.blog_url` — optional link to the tool's blog. Use this field, not a top-level `blog` key (landscape2 1.2.0 warns on it and drops it).
- `extra.documentation_url` — prefer the page describing the methodology, else the main user docs. Point to the current/latest version, not an `archive/` path. Methodology spread over several pages: link the main docs page. Skip a page that only claims a methodology without publishing it.
- `project` — exactly two values exist. `"archived"` greys the tool out; `"in-active-use-by-members"` means member organizations use it in practice. It is **not** CNCF-style maturity. Set `"in-active-use-by-members"` only when member usage is explicitly known. Nothing reported by a tool's authors derives it. The working group archives and removes entries by the rules in [MAINTAINING.md](MAINTAINING.md#removing-and-archiving-entries).
- `license` — leave it out; landscape2 fetches it from GitHub. Set it only next to a `repo_url`, to override what GitHub reports (GitHub detects nothing or the wrong license). Without a `repo_url` the field is silently dropped and never renders. Never guess: when the license is unclear (no LICENSE file, custom terms, © notice without a grant, repo and website disagree), leave it out.

### Categories

Every tool belongs in exactly one primary category: the semantically best fit, judged against what the items already there actually do, not only the tool's stated purpose.

A tool appears in at most 2 categories in total. Every additional category goes into `second_path` as a `"Category / Subcategory"` string; both parts must match names in `data.yml` exactly. Exclude the primary category from `second_path`. A subcategory's items include entries whose `second_path` names it, so read both before stating what a subcategory holds.

Gotcha: a new top-level category also needs a `groups:` entry in `settings.yml`, or it does not render on the site.

### Logos

Logos live in the [logos](./logos/) directory:

- `logos/` — the tool's own logo (SVG preferred; PNG, JPG and WebP accepted). Prefer a mark on a white or light background, matching the rest of the landscape.
- `logos/organization/` — the parent organization's logo. Use it only if that organization has exactly one tool in the whole landscape; otherwise use a placeholder.
- `logos/unofficial/` — generated text-only placeholder.

Filenames are lowercase kebab-case, initials and punctuation included (`CO2.js.svg` → `co2-js.svg`).

To generate a placeholder, run [`.agents/skills/add-logo/scripts/generate_logo.py`](./.agents/skills/add-logo/scripts/generate_logo.py). The script renders the tool name in the libre font [Roboto Condensed](https://fonts.google.com/specimen/Roboto+Condensed). Earlier placeholders used [Text-SVG-Generator](https://text-to-svg.com/) with the font "Impact". Max aspect ratio and line-break rules for generated placeholders are in the [`add-logo` skill](./.agents/skills/add-logo/SKILL.md).

### Badges

`badges/` holds one badge per subcategory name, linked from [BADGES.md](BADGES.md) and [BADGES_SHIELDS_IO.md](BADGES_SHIELDS_IO.md). The lists follow `data.yml` order. Badges are derived from the subcategory names in `data.yml`; do not edit badge files or the two lists by hand. Maintainers sync them after a subcategory change (see the [`badges` skill](.agents/skills/badges/SKILL.md)).

### Pull requests

Work goes out as a branch plus a pull request: never commit on `main`, even locally.

The [PR template](.github/pull_request_template.md) fits a new-tool PR only. Link fixes, logo updates and data fixes take a short body instead. Keep a new-tool PR short too: answer the template headings briefly, do not repeat a point across sections, and leave out headings that add nothing. A PR that fixes an issue ends with `Closes #<issue>` on its own last line, so the merge closes the issue.

### Validation

Run all three checks before finishing any YAML change:

```sh
landscape2 validate data     --data-file data.yml
landscape2 validate settings --settings-file settings.yml
landscape2 validate guide    --guide-file guide.yml
```

`validate` does not check that logo files exist. Verify every `logo:` reference points to an existing file under `logos/`.

## Local usage

Prerequisites:

- Install [landscape2](https://github.com/cncf/landscape2/blob/main/README.md#installation).
- Optional: provide a GitHub token with the `public_repo` scope in the `GITHUB_TOKENS` environment variable. Without a token, the GitHub-related information is missing from the build.

Build the site:

```sh
landscape2 build \
--data-file data.yml \
--settings-file settings.yml \
--guide-file guide.yml \
--logos-path logos \
--cache-dir cache \
--output-dir build
```

Serve the site:

```sh
landscape2 serve --landscape-dir build
```
