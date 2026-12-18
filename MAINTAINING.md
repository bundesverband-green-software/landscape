# Maintaining the Green Software Landscape

Working rules of the Arbeitskreis "Tools & Messverfahren" of Bundesverband Green Software for maintaining the landscape. Contributor-facing requirements live in [CONTRIBUTING.md](CONTRIBUTING.md); per-task procedures live in `.agents/skills/*/SKILL.md`.

## Admitting a tool

- **Submitted by its authors:** the prerequisites and the methodology requirement in [CONTRIBUTING.md](CONTRIBUTING.md#methodology-requirement) are a hard gate. A tool missing one is not admitted.
- **Added on our own initiative:** the question is whether the tool fills a hole in the tree — a subcategory that holds no such tool, a maintained replacement for an entry that died, or a data or method scope that no entry covers.

## Review and merge

- At least one review by a working-group member.
- A PR that adds new content, deletes content, or changes a category, a scope definition, or these rules stays open for at least one week before merge. Every working-group member can review it during that week. Small technical and textual fixes skip the waiting period.
- All three `landscape2 validate` commands pass (see [CONTRIBUTING.md](CONTRIBUTING.md#validation)), and every `logo:` references an existing file.

## Link check

The weekly [link-check workflow](.github/workflows/link-check.yml) checks every URL in `data.yml`. Only `broken` findings (4xx, DNS failure, redirect loop) block a merge. `suspect` and `challenge` never do — bot protection cannot be told apart from a denial.

## Categories

Categories group tools by what is measured: measurement scope or system level, never by artifact type.

- A subcategory name says what the tools in it do (profiling and tuning, not only profiling) and never repeats its top-level category's name.
- A subcategory whose scope is not self-explanatory (Public Cloud, Bare-Metal & Host Level, Kubernetes) gets a one-sentence definition in `guide.yml` in both the German and the English section, and a matching hint in the issue template dropdowns.
- Restructuring (adding, renaming, moving or dropping a category or subcategory): update `settings.yml` `groups:`, every `second_path` pointing at a moved or renamed name, the `guide.yml` scope definitions and the issue template dropdowns; then run the badges skill and validate.
