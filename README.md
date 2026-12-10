# Green Software Landscape

This is the tool landscape for **Green Software** provided by the German organization [Bundesverband Green Software](https://www.bundesverband-green-software.de/).

URL: <https://landscape.bundesverband-green-software.de>

The CNCF tool [landscape2](https://github.com/cncf/landscape2/) is used to generate the landscape website.

## Propose a new tool

The landscape is open to all Green Software tools. We require only a few prerequisites:

- the project relates to Green Software
- the tool is publicly available and functional (minimum beta status)
- user documentation exists (installation guide, usage instructions, or tutorial)
- methodology documentation explains how metrics are calculated (data sources, key formulas, underlying assumptions). See [Methodology](#methodology)

The entry stays out until every prerequisite is met.

To propose a new tool, create an issue with the [Tool Proposal](https://github.com/bundesverband-green-software/landscape/issues/new?template=propose_tool_issue_template.yml) template and fill in the required information.

To propose an AI service provider (inference, model serving, GPU compute, routing, or managed AI services), use the [AI Service Provider Proposal](https://github.com/bundesverband-green-software/landscape/issues/new?template=propose_ai_provider_issue_template.yml) template instead.

## Methodology

A number is only useful if you can trace how it was produced. Every tool in this landscape must therefore publish how its metrics are measured or calculated: the data sources, the key formulas, the underlying assumptions and the known limitations. Where possible, its "Documentation" link points directly to that documentation, so you can judge its numbers there.

See [CONTRIBUTING.md](CONTRIBUTING.md#methodology-requirement) for the full documentation requirements and an example of a sufficient methodology statement.

## Badges

If you have been added to the Green Software Landscape you can show your effort of building a great tool by
linking to the landscape with a badge.

It looks like this: [![Badge](./badges/public-cloud.svg)](https://landscape.bundesverband-green-software.de/)

Find all badge links with hosting on GitHub here: [Badges List](./BADGES.md)

If you prefer shields.io, please find all links to Shields.io here: [Shields.io Badges list](./BADGES_SHIELDS_IO.md)

## Contributing

To contribute, see [CONTRIBUTING.md](CONTRIBUTING.md).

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
