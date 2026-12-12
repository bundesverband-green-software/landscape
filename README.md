# Green Software Landscape

This is the tool landscape for **Green Software** provided by the German organization [Bundesverband Green Software](https://www.bundesverband-green-software.de/).

URL: <https://landscape.bundesverband-green-software.de>

The CNCF tool [landscape2](https://github.com/cncf/landscape2/) is used to generate the landscape website.

## Propose a new tool

The landscape is open to all Green Software tools. We only require a minimal set of prerequisites:

- **The project must be related to Green Software**
- **The tool must be publicly available and functional** (minimum beta status)
- **User documentation must be provided** (installation guide, usage instructions, or tutorial)
- **Methodology documentation must explain how metrics are calculated** (data sources, key formulas, underlying assumptions). See [Methodology requirement](#methodology-requirement)

If you would like to propose a new tool for the landscape, please create an issue using the template [Tool Proposal](https://github.com/bundesverband-green-software/landscape/issues/new?template=propose_tool_issue_template.yml) and fill in the required information.

To propose an AI service provider (inference, model serving, GPU compute, routing, or managed AI services), use the [AI Service Provider Proposal](https://github.com/bundesverband-green-software/landscape/issues/new?template=propose_ai_provider_issue_template.yml) template instead.

The entry stays out until every prerequisite is met.

## Methodology requirement

Methodology is a central criterion for us. A tool's results can only be assessed if it is traceable how they were measured and calculated.

**What has to be documented.** For every metric the tool outputs, public documentation describes the measurement or calculation approach, and the data sources, key formulas and underlying assumptions behind it. Complete mathematical formulas are not required, but the basic methodology has to be clear. Known limitations belong in there as well. A stated gap costs nothing, an unstated one makes the numbers unusable.

**Values the tool does not compute itself.** A tool that consumes a value from another service (grid carbon intensity from an API, emission factors from a database, output of another tool) names that service and links its methodology. If the service publishes no methodology, the proposal says so in one line, and the entry makes no measured-reduction claim.

**Tools without an output metric.** A tool that computes no metric needs no methodology. One line in the proposal says what the tool does instead.

**Where it has to be documented.** Anywhere public that we can link, in the current documentation rather than an archived copy. A page that only claims a methodology without publishing it does not count. The link goes into `extra.documentation_url` in `data.yml`. A repository README counts when it is the only documentation, and it gets linked even when the repository is also the homepage.

**What the [Tool Proposal](https://github.com/bundesverband-green-software/landscape/issues/new?template=propose_tool_issue_template.yml) issue asks.** The template asks for:

- the metrics the tool outputs
- whether it measures directly or model-based
- for direct measurement, the hardware, power meters and sampling configuration
- for a model-based approach, the source data behind each model
- the service behind every value the tool takes from another service, and that service's methodology
- for carbon emissions, the grid intensity method (market or location based) and the emission scopes covered

Example of a methodology statement that satisfies this:

> Carbon emissions are calculated as the sum of operational and embodied emissions. The tool uses model-based measurement with CPU utilization as the primary input. Operational emissions combine CPU utilization measurements with energy intensity coefficients from [Cloud Carbon Footprint](https://www.cloudcarbonfootprint.org/docs/methodology#appendix-i-energy-coefficients) and location-based average grid intensity from regional carbon intensity data. Embodied emissions are derived from [BoaviztAPI](https://api.boavizta.org/docs), covering the manufacturing impact of CPU, RAM, and storage components allocated over their expected lifespan. Emission scopes covered: Scope 2 (operational) and Scope 3 (embodied hardware). Current limitations: network infrastructure and peripheral components are not yet included in the calculation.

## Structure

The file `data.yml` includes all the information about the tools and the categories. To add/edit tools, only this file has to be changed.
Every tool is part of one category. By using the field `second_path`, a tool can be displayed in more than one category.
The available fields are explained [here](https://github.com/cncf/landscape2/blob/main/docs/config/data.yml).

The field `project` is not used to specify the maturity in the sense of the CNCF. Instead, we use it to highlight tools that are used in practice by member organiations of the Bundesverband Green Software. If that is the case, the field is set to: `project: "in-active-use-by-members"`

Logos are placed in the [logos](./logos/) directory. If there is no logo available, we either use the logo of the organization behind the project (subfolder [organization](./logos/organization/)) or we generate a basic text-only logo (subfolder [unofficial](./logos/unofficial/)). To generate a text-based logo, use the script [`.agents/skills/add-logo/scripts/generate_logo.py`](./.agents/skills/add-logo/scripts/generate_logo.py), which renders the tool name in the libre font [Roboto Condensed](https://fonts.google.com/specimen/Roboto+Condensed). Earlier placeholders were generated with [Text-SVG-Generator](https://text-to-svg.com/) using the font "Impact".

The definition of how the categories are split into the two groups, measurement and optimization, can be found in the file `settings.yml`.

## Local usage

Prerequisites:

- install [landscape2](https://github.com/cncf/landscape2/blob/main/README.md#installation)
- optional: provide a GitHub token with `public_repo` scope in the `GITHUB_TOKENS` environment variable (if not given, GitHub related information are missing)

Build:

```sh
landscape2 build \
--data-file data.yml \
--settings-file settings.yml \
--guide-file guide.yml \
--logos-path logos \
--cache-dir cache \
--output-dir build
```

Serve:

```sh
landscape2 serve --landscape-dir build
```

## Badges

If you have been added to the Green Software Landscape you can show your effort of building a great tool by
linking to the landscape with a badge.

It looks like this: [![Badge](./badges/public-cloud.svg)](https://landscape.bundesverband-green-software.de/)

Find all badge links with hosting on GitHub here: [Badges List](./BADGES.md)

If you prefer shields.io, please find all links to Shields.io here: [Shields.io Badges list](./BADGES_SHIELDS_IO.md)

## Credits

Existing tool lists that we have taken inspiration from when creating and updating this tool landscape:

- Green Software Foundation's awesome list: <https://github.com/Green-Software-Foundation/awesome-green-software>
- GitHub's Green Software Directory <https://github.com/github/GreenSoftwareDirectory>
- GitHub's Green Software topic list: <https://github.com/topics/green-software>
- ClimateTriage: <https://climatetriage.com/category/consumption>
- Tim Schade: <https://github.com/schaDev/GreenCoding-measuring-tools>
- Andreas Weber: <https://green-software-big-picture.org>
- Green Coding Solutions: <https://www.green-coding.io/products>
- CNCF Sustainability TAG: <https://tag-env-sustainability.cncf.io/landscape/#observability-tooling>
- Luís Cruz 2021: <https://luiscruz.github.io/2021/07/20/measuring-energy.html>
- Guldner et al. 2024: <https://www.sciencedirect.com/science/article/pii/S0167739X24000384>
