---
name: add-tool
description: Add a tool to the landscape's data.yml, or check whether a candidate fits the landscape and which category it belongs in, either from a "Tool Proposal" GitHub issue (number or URL) or a bare tool URL/name.
---

# Add a tool from a proposal issue

Repo: `bundesverband-green-software/landscape`. The proposal author is a stranger and the issue template is only a guide — **verify everything against the repository and flag inconsistencies instead of guessing.**

Fit comes before fields. For a tool submitted by its authors, the landscape admits it only if it is Green Software related, publicly available and functional (minimum beta), and ships user docs plus methodology docs (prerequisites and detailed methodology requirement in `CONTRIBUTING.md`). A candidate missing one still gets its item built, but the gap goes into the Step 6 report: admitting it is a maintainer decision that the report flags. For a tool the working group adds on its own initiative (bare URL/name), the test is whether it fills a hole in the tree (`MAINTAINING.md#admitting-a-tool`); report whether it does. The item block's field rules live in `CONTRIBUTING.md#tool-entries`.

## Step 1 — get the input

**A proposal issue** (number or URL):

```sh
gh issue view <NUMBER-OR-URL> --repo bundesverband-green-software/landscape \
  --json number,title,body,url
```

Parse the body by its `### Heading` sections. `_No response_` means empty.

**A bare tool URL or name** (no issue): research the tool instead.

- GitHub repo: `gh repo view <owner/repo> --json name,description,homepageUrl,url,isArchived,licenseInfo`
- Fetch the homepage and the repo README/docs to learn what the tool does.

Nothing is curated in this mode (methodology, status), so every field is inferred: mark it as inferred in the Step 6 report and flag it for maintainer review; when the PR body asks a reviewer, name the maintainer (@handle). Also state in the report which hole in the tree the tool fills (`MAINTAINING.md#admitting-a-tool`) — an empty subcategory, a maintained replacement for a dead entry, or an uncovered data or method scope — or that it fills none.

## Step 2 — resolve categories against the current tree

The template's category options are written as `Category / Subcategory (hint)` paths: strip the ` (hint)` suffix and you have the path. Its two dropdowns map to the two `groups:` in `settings.yml` (measurement, optimization).

Read the tree from `data.yml`, the source of truth — it changes independently of the template:

```sh
python3 -c "
import yaml
for c in yaml.safe_load(open('data.yml'))['categories']:
    print(c['name'])
    for s in c['subcategories']:
        print('  /', s['name'])
        for i in s.get('items') or []:
            print('      -', i['name'])
"
```

Match every proposed path to one in the tree. A path that exists is not a path that fits: the dump prints each subcategory's items, so compare the tool against the items already there before accepting a proposal's choice — a proposal names a category from the tool's purpose, and the entries in it may do something else. Pick the path that fits the tool **semantically best** as its primary location — that is where the `- item:` block is inserted. Every other resolved path becomes a `second_path` entry (`"Category / Subcategory"`), excluding the primary.

A tool appears in **at most 2 categories in total** (primary plus its `second_path` entries, `CONTRIBUTING.md#categories`). If the proposal selects more, keep the best-fitting ones and flag the rest for the user to decide.

**Flag** any proposed category that:

- does not exist in the tree (the template drifts from the tree — flag it so the template can be fixed too)
- is ambiguous and cannot be resolved from context
- names a top-level category without a subcategory
- looks wrong for the tool described (e.g. a measurement tool proposed only under an optimization category)
- sits in a subcategory whose existing items do a different thing (a tool applying one fixed factor proposed under grid-intensity shifting)

## Step 3 — build the item

```yaml
          - item:
            name: <proposal Name, or the tool's name>
            description: <SHORT plain text — see below>
            homepage_url: <explicit homepage, else repo URL; required>
            repo_url: <if given>
            logo: <required; from proposal, add-logo, or found logo>
            project: "archived"   # only if deprecated/archived
            second_path:
              - "<Category / Subcategory>"
            extra:
              documentation_url: <docs/methodology URL>
```

What a proposal changes:

- **`description`** — condense it from the proposal's description (issue) or the homepage/repo description (bare URL), stripping the markup. Methodology detail belongs in `extra.documentation_url` and the PR: studies and factors change, so a short statement at most.
- **`project`** — `"archived"` when the status is "Deprecated / Archived" or the repo is archived. Nothing in a proposal derives `"in-active-use-by-members"`: set it only if explicitly known, and flag it.
- **`logo`** — required by the schema, so an entry without it fails validation. Use the proposal's logo only if it is a usable file in `logos/`. Otherwise **do not insert the item**: run the `add-logo` skill first, then continue.
- **`license`** — never set it from a guess. Follow `CONTRIBUTING.md#tool-entries`: only next to a `repo_url`, to override what GitHub reports. When the license is unclear (no LICENSE file, custom terms like a TERMS.md, a © notice without a grant, or repo and website disagree), set nothing and flag it.

## Step 4 — methodology answers

There is **no field** for the methodology answers (metrics, grid intensity method, scopes, direct/model, source data), and `description` is deliberately short. Instead:

- record the methodology documentation URL in `extra.documentation_url`
- carry the methodology answers into the **PR description**, past the item block, where maintainers review them

A proposal with no methodology URL gets flagged.

## Step 5 — insert and validate

Insert the block at the resolved primary location, matching the surrounding 2-space indentation, then:

```sh
landscape2 validate data --data-file data.yml
```

## Step 6 — report

End with a short **Needs human decision** list covering every flag from above (unknown categories, missing logo, unclear status, unclear license, missing methodology URL, suspicious category choices), and say explicitly when there are none.
