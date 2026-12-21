# Suggest the landscape badge to the listed repositories

We started providing badges a few days ago, one per sub-category: GitHub-hosted versions in [BADGES.md](https://github.com/bundesverband-green-software/landscape/blob/main/BADGES.md) and shields.io versions in [BADGES_SHIELDS_IO.md](https://github.com/bundesverband-green-software/landscape/blob/main/BADGES_SHIELDS_IO.md). I think it would make sense to open an issue in all open source repositories. This issue is to settle the wording before we do that.

## Scope

- 92 landscape entries link a repository. That leaves 78 distinct GitHub repositories after dropping 10 archived entries, two repositories that are not on GitHub (Perf, kernel.org; FreeIPMI, savannah.gnu.org), and after collapsing entries that share a repository (WebNRG → `green-metrics-tool`, Green Algorithms Calculator (AI) → Green Algorithms Calculator).
- 7 repositories already carry the badge and are skipped: `green-metrics-tool`, `eco-ci-energy-estimation`, `cloud-energy`, `DigitalPebble/aspen`, `DigitalPebble/spruce`, `hitabisgmbh/oaklean`, `neuland/tokendashboard`.
- 71 issues remain. Drafts and the repository table: branch [`badge-issue-drafts`](https://github.com/bundesverband-green-software/landscape/tree/badge-issue-drafts/badge-issues), the table is in its `README.md`.
- Every README was fetched and searched for `bundesverband-green-software` and `Green%20Software%20Landscape`. No other repository has it.

## Template

Each issue uses the **primary** sub-category of the landscape entry for the preview and the snippets. The other sub-categories of the entry (from `second_path`) are mentioned in one sentence, since other badges fit as well. A short clause from the landscape description of each tool says what the tool does.

Example: CodeCarbon

````markdown
Hi!
The [Green Software Landscape](https://landscape.bundesverband-green-software.de) is an open-source directory of tools that help developers understand and reduce the environmental impact of software. We at the [Bundesverband Green Software](https://www.bundesverband-green-software.de/), a German non-profit association with more than 30 member companies, maintain it. The landscape data and site configuration live in the [bundesverband-green-software/landscape](https://github.com/bundesverband-green-software/landscape) repository.

The landscape groups entries into categories so developers can find tools for specific sustainability tasks. A tool is listed when it fits one or more of those categories. Inclusion is a directory listing, not a certification or an assessment of a tool's impact. We list CodeCarbon because it fits the **Code Level Energy Measurement** sub-category and can help developers measure and track the carbon emissions of compute-intensive code.

We have started to offer badges, one for each landscape sub-category. The badge for **Code Level Energy Measurement** links to the landscape, where readers can find CodeCarbon and the other tools in this sub-category. Adding it to your README helps readers discover CodeCarbon and the wider community building tools for software sustainability. We would be grateful if you included it. We suggest this badge:

[![Green Software Landscape: Code Level Energy Measurement](https://raw.githubusercontent.com/bundesverband-green-software/landscape/refs/heads/main/badges/code-level-energy-measurement.svg)](https://landscape.bundesverband-green-software.de)

To add it to your README, copy either Markdown line:

Badge hosted in our repo ([list of all badges](https://github.com/bundesverband-green-software/landscape/blob/main/BADGES.md)):

```markdown
[![Green Software Landscape: Code Level Energy Measurement](https://raw.githubusercontent.com/bundesverband-green-software/landscape/refs/heads/main/badges/code-level-energy-measurement.svg)](https://landscape.bundesverband-green-software.de)
```

Via shields.io ([list of all shields.io badges](https://github.com/bundesverband-green-software/landscape/blob/main/BADGES_SHIELDS_IO.md)):

```markdown
[![Green Software Landscape: Code Level Energy Measurement](https://img.shields.io/badge/Green%20Software%20Landscape-Code%20Level%20Energy%20Measurement-grey?labelColor=rgb%283%2C150%2C69%29)](https://landscape.bundesverband-green-software.de)
```

Adding the badge is optional. If you prefer not to include it, close this issue. We will keep listing CodeCarbon whether or not you add a badge. Suggestions for making the badge more useful to maintainers are very welcome.
````

For projects of the Green Software Foundation (`if`, `if-carmen`, `carbon-aware-sdk`) an acknowledgment paragraph is added after the introduction, because they maintain [awesome-green-software](https://github.com/Green-Software-Foundation/awesome-green-software), one of the sources of inspiration for the landscape:

> We know the Green Software Foundation's [awesome-green-software](https://github.com/Green-Software-Foundation/awesome-green-software) list and took it as one of our sources of inspiration for the landscape — thank you for maintaining it. The landscape is meant to give an easy to consume, visualised overview of the green software ecosystem.

For member organizations and organizations close to the Bundesverband (green-coding-solutions, green-kernel, bluehands, envite-consulting, RETIT) the introduction is dropped and a simplified template is used. The same simplified template is used for gwittebolle/claude-carbon and liti-dev/vscarbon, whose maintainers already know the landscape. That is 9 of the 71 drafts.

One exception: for `caas-team/GoKubeDownscaler` the badge was already offered in [#80](https://github.com/bundesverband-green-software/landscape/pull/80) and the maintainer agreed to add it, so that issue links the pull request and leaves out the closing optional line.

## Before posting

- Check each repository's `CONTRIBUTING.md` and issue templates first; hold back where bulk or agent-written issues are unwelcome.
- Post one issue per repository, nothing until this issue is settled.

## Feedback

@ArneTR @KollinFreise @glatzg @saboehme @hagemic

What do you think about this approach? Is it ok to open 71 issues just to propose to add our badge to their repository?
Also let me know, if you have feedback to the template.
