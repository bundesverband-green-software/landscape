# Contributing

Thank you for wanting to improve the Green Software Landscape!

To add a tool, use the issue template from the README, section [Propose a new tool](README.md#propose-a-new-tool). We also accept pull requests that add the tool directly to `data.yml`.

Every new tool must meet these prerequisites:

- the project relates to Green Software
- the tool is publicly available and functional (minimum beta status)
- user documentation exists (installation guide, usage instructions, or tutorial)
- methodology documentation explains how metrics are calculated (data sources, key formulas, underlying assumptions)

## Methodology requirement

Methodology is a central criterion for us. You can only assess a tool's results if you can trace how they were measured and calculated.

### What to document

For every metric a tool outputs, its public documentation describes the measurement or calculation approach, the data sources, the key formulas and the underlying assumptions. Complete mathematical formulas are not required, but the basic methodology must be clear. Known limitations belong in the documentation too. A stated gap costs nothing. An unstated one makes the numbers unusable.

A tool that consumes a value it does not compute itself (grid carbon intensity from an API, emission factors from a database, output of another tool) names that service and links its methodology. If the service publishes no methodology, the proposal says so in one line, and the entry makes no measured-reduction claim.

A tool that computes no metric needs no methodology. One line in the proposal says what the tool does instead.

### Where to document

Document the methodology anywhere public that we can link, in the current documentation rather than an archived copy. A page that only claims a methodology without publishing it does not count. The link goes into `extra.documentation_url` in `data.yml`. A repository README counts when it is the only documentation, and it gets linked even when the repository is also the homepage.

### Methodology questions

The [Tool Proposal](https://github.com/bundesverband-green-software/landscape/issues/new?template=propose_tool_issue_template.yml) issue template asks for:

- the metrics the tool outputs
- whether it measures directly or uses a model
- for direct measurement: the hardware, the power meters and the sampling configuration
- for a model-based approach: the source data behind each model
- the service behind every value the tool takes from another service, and that service's methodology
- for carbon emissions: the grid intensity method, market-based or location-based, and the emission scopes covered

An example of a methodology statement that meets these requirements:

> Carbon emissions are calculated as the sum of operational and embodied emissions. The tool uses model-based measurement with CPU utilization as the primary input. Operational emissions combine CPU utilization measurements with energy intensity coefficients from [Cloud Carbon Footprint](https://www.cloudcarbonfootprint.org/docs/methodology#appendix-i-energy-coefficients) and location-based average grid intensity from regional carbon intensity data. Embodied emissions are derived from [BoaviztAPI](https://api.boavizta.org/docs), covering the manufacturing impact of CPU, RAM, and storage components allocated over their expected lifespan. Emission scopes covered: Scope 2 (operational) and Scope 3 (embodied hardware). Current limitations: network infrastructure and peripheral components are not yet included in the calculation.

## Structure

`data.yml` holds all information about the tools and the categories. To add or edit a tool, change only this file. Every tool belongs to one category. The `second_path` field displays a tool in additional categories. The [landscape2 documentation](https://github.com/cncf/landscape2/blob/main/docs/config/data.yml) explains the available fields.

The `project` field does not specify CNCF-style maturity. We set it to `project: "in-active-use-by-members"` to highlight tools that member organizations of the Bundesverband Green Software use in practice.

Logos live in the [logos](./logos/) directory. If no tool logo exists, use the logo of the organization behind the project (subfolder [organization](./logos/organization/)) or generate a text-only placeholder (subfolder [unofficial](./logos/unofficial/)). To generate a placeholder, run [`.agents/skills/add-logo/scripts/generate_logo.py`](./.agents/skills/add-logo/scripts/generate_logo.py). The script renders the tool name in the libre font [Roboto Condensed](https://fonts.google.com/specimen/Roboto+Condensed). Earlier placeholders used [Text-SVG-Generator](https://text-to-svg.com/) with the font "Impact".

`settings.yml` defines how the categories split into the two groups, measurement and optimization.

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
