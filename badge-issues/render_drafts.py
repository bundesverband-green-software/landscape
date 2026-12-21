"""Regenerate the badge issue drafts after a template wording change."""

import re, pathlib

BASE = pathlib.Path(__file__).resolve().parent

BENEFITS = {
    'AxaFrance__dailyclean': 'can reduce energy use by shutting down pods on a schedule',
    'Boavizta__boaviztapi': 'provides environmental impact data for IT equipment',
    'Boavizta__cloud-scanner': 'calculates the environmental impacts of cloud compute and storage instances',
    'Boavizta__datavizta': 'estimates the environmental impacts of servers, cloud instances, and user terminals',
    'Boavizta__e-footprint': 'models the environmental impact of digital services',
    'Cambridge-Sustainable-Computing-Lab__Green-Algorithms-calculator': 'estimates the carbon footprint of computational tasks',
    'ColinIanKing__powerstat': 'measures machine power consumption',
    'DigitalPebble__spruce': 'helps estimate the environmental impact of cloud usage',
    'FairCompute__energy-monitoring-tool': 'tracks the energy consumption of software at process level',
    'FairwindsOps__goldilocks': 'helps set resource requests and limits for Kubernetes workloads',
    'Green-Software-Foundation__carbon-aware-sdk': 'helps developers build applications that shift workloads to cleaner electricity',
    'Green-Software-Foundation__if-carmen': 'measures the carbon footprint of cloud-based software',
    'Green-Software-Foundation__if': 'provides a framework for modeling and analyzing the environmental impact of software systems',
    'GreenAI-Uppa__AIPowerMeter': 'monitors the energy usage of machine learning programs',
    'Helmholtz-AI-Energy__perun': 'calculates the energy consumption of Python scripts',
    'PrunaAI__pruna': 'helps developers deliver faster, more efficient models',
    'RETIT__opentelemetry-javaagent-extension': 'collects resource demand data and publishes carbon emissions',
    'Root-Branch__cardamon-core': 'helps development teams measure the power consumption and carbon emissions of their software',
    'S2-group__android-runner': 'automates measurement-based experiments on Android apps',
    'S2-group__experiment-runner': 'automates measurement-based experiments across platforms',
    'ScottLogic__sl-tech-carbon-estimator': 'gives a high-level overview of possible carbon impact areas in an IT estate',
    'aknostic__keit': 'adds grid carbon intensity and embodied carbon to Kepler energy data',
    'alumet-dev__alumet': 'collects energy and resource metrics and attributes consumption to processes, containers and jobs',
    'bluehands__Carbon-Aware-Computing': 'provides real-time and forecast carbon intensity data for European countries',
    'bluehands__Website-Carbon-Meter': 'tracks the carbon emissions of a website as live metrics',
    'borisruf__carbon-footprint-modeling-tool': 'helps create, share, and compare carbon footprint scenarios',
    'caas-team__GoKubeDownscaler': 'scales Kubernetes workloads down during off-hours to reduce energy consumption and cost',
    'ceems-dev__ceems': 'provides energy and emissions metrics for HPC, VM, and container workloads',
    'cnumr__GreenIT-Analysis': 'analyzes websites for green IT best practices',
    'elevated-systems__compute-gardener-scheduler': 'schedules Kubernetes pods based on real-time carbon intensity and electricity pricing',
    'envite-consulting__camunda-carbon-reductor': 'helps optimize business processes to reduce carbon emissions',
    'fenrus75__powertop': 'diagnoses power consumption and power management issues on Linux',
    'firefox-devtools__profiler': 'profiles the power consumption of websites in Firefox',
    'fvaleye__tracarbon': 'tracks device energy consumption and calculates carbon emissions',
    'green-code-initiative__creedengo-rules-specifications': 'identifies energy inefficiencies in code',
    'green-coding-solutions__hog': 'monitors the power consumption of desktop applications',
    'green-kernel__powerletrics': 'monitors process-level power consumption on Linux',
    'green-kernel__procpower': 'exposes per-PID runtime, I/O, and energy-related statistics on Linux',
    'guillermollopis__soma-ai-emission-factors': 'provides carbon, energy and water emission factors per million AI inference tokens',
    'gwittebolle__claude-carbon': 'estimates the CO2e of Claude Code sessions from token counts',
    'hitabisgmbh__oaklean': 'helps analyze and optimize the energy efficiency of Node.js applications',
    'hubblo-org__scaphandre': 'monitors energy consumption metrics for bare metal hosts and QEMU/KVM virtual machines',
    'huggingface__AIEnergyScore': 'rates AI models by GPU energy consumption and energy efficiency',
    'huggingface__optimum-benchmark': 'ranks large language models by inference performance and energy consumption',
    'intel__pcm': 'monitors performance and energy metrics for Intel processors',
    'joular__joularjx': 'monitors software power consumption at the source code level',
    'joular__powerjoular': 'monitors real-time power consumption of software and hardware components',
    'joule-profiler__joule-profiler': 'profiles the energy of a Linux program and splits the run into named phases',
    'KernelTuner__kernel_tuner': 'auto-tunes GPU kernels for speed or energy',
    'kedacore__keda': 'scales applications based on event metrics from various sources',
    'kleis-technology__cloud-assess': 'automates the assessment of the environmental impacts of cloud services',
    'kube-green__kube-green': 'reduces the CO2 footprint by shutting down idle Kubernetes resources',
    'kubernetes-sigs__karpenter': 'helps improve application availability and cluster efficiency',
    'liti-dev__vscarbon': 'shows live grid carbon intensity and helps time energy-intensive tasks',
    'marmelab__greenframe-cli': 'estimates the carbon footprint of a user scenario on a web application',
    'ml-energy__leaderboard': 'compares the inference time and energy consumption of generative AI models',
    'ml-energy__zeus': 'measures and optimizes the energy consumption of deep learning workloads',
    'mlco2__codecarbon': 'can help developers measure and track the carbon emissions of compute-intensive code',
    'mlco2__ecologits': 'tracks the energy consumption and environmental impacts of generative AI models used through APIs',
    'mlco2__impact': 'estimates the carbon footprint of machine learning computations',
    'msg-systems__jpowermonitor': 'measures energy consumption in Java tests and applications',
    'neuland__tokendashboard': 'collects token consumption across AI coding agents and estimates associated carbon emissions and API cost',
    'powdroid-project__powdroid': 'measures the power consumption of Android applications',
    'powerapi-ng__powerapi': 'helps build software-defined power meters',
    'powerapi-ng__pyRAPL': 'measures the energy consumption of Python code using Intel RAPL',
    'saintslab__carbontracker': 'tracks and predicts the energy consumption and carbon footprint of training deep learning models',
    'sustainable-computing-io__kepler': 'estimates workload energy consumption and exports it as Prometheus metrics',
    'sustainableaigroup__CLEER': 'ranks closed AI models by estimated inference energy consumption and carbon emissions',
    'tdurieux__EnergiBridge': 'measures the energy consumption of software across operating systems and hardware architectures',
    'thegreenwebfoundation__co2.js': 'estimates the carbon emissions of websites and web applications',
    'thegreenwebfoundation__grid-aware-websites': 'helps websites adapt to the carbon intensity of the electricity grid',
    'thegreenwebfoundation__grid-intensity-go': 'provides access to carbon intensity data from various sources',
    'tidegap__tidegap': "queues an AI agent's non-urgent tasks and runs them at the cleanest grid hour before the deadline",
    'wattwisegames__watt-wiser': 'estimates and benchmarks software energy consumption on Linux, macOS, and Windows',
}

LANDS = 'https://landscape.bundesverband-green-software.de'
ORG = 'https://www.bundesverband-green-software.de/'
REPO = 'https://github.com/bundesverband-green-software/landscape'
AWESOME = 'https://github.com/Green-Software-Foundation/awesome-green-software'
BADGES = 'https://github.com/bundesverband-green-software/landscape/blob/main/BADGES.md'
SHIELDS = 'https://github.com/bundesverband-green-software/landscape/blob/main/BADGES_SHIELDS_IO.md'

GSF_PARA = (
    f"We know the Green Software Foundation's [awesome-green-software]({AWESOME}) list and took it as one "
    "of our sources of inspiration for the landscape — thank you for maintaining it. The landscape is meant "
    "to give an easy to consume, visualised overview of the green software ecosystem."
)

def badge_para(tool, cat, gokube):
    p = (
        f"We have started to offer badges, one for each landscape sub-category. The badge for **{cat}** links "
        f"to the landscape, where readers can find {tool} and the other tools in this sub-category. Adding it "
        f"to your README helps readers discover {tool} and the wider community building tools for software "
        "sustainability. We would be grateful if you included it."
    )
    if gokube:
        p += ' ' + gokube
    return p + ' We suggest this badge:'

def snippets(host, shields):
    return f"""To add it to your README, copy either Markdown line:

Badge hosted in our repo ([list of all badges]({BADGES})):

```markdown
{host}
```

Via shields.io ([list of all shields.io badges]({SHIELDS})):

```markdown
{shields}
```"""

def closing(tool, gokube):
    if gokube:
        return (
            f"We will keep listing {tool} whether or not you add a badge. Suggestions for making the badge "
            "more useful to maintainers are very welcome."
        )
    return (
        f"Adding the badge is optional. If you prefer not to include it, close this issue. We will keep "
        f"listing {tool} whether or not you add a badge. Suggestions for making the badge more useful to "
        "maintainers are very welcome."
    )

def full_listing_para(tool, cat, benefit, seconds, added):
    p = (
        "The landscape groups entries into categories so developers can find tools for specific sustainability "
        "tasks. A tool is listed when it fits one or more of those categories. Inclusion is a directory "
        f"listing, not a certification or an assessment of a tool's impact. We list {tool} because it fits "
        f"the **{cat}** sub-category and {benefit}."
    )
    if seconds:
        p += f" {tool} is also listed under {seconds}, so other badges may fit as well."
    if added:
        p += ' ' + added
    return p

files = sorted(str(p) for p in BASE.glob('*.md') if p.name not in ('README.md', 'landscape-issue-draft.md'))
assert len(files) == 74, len(files)
assert set(BENEFITS) == {pathlib.Path(f).stem for f in files}, (set(BENEFITS) ^ {pathlib.Path(f).stem for f in files})

bodies = {}
for f in files:
    stem = pathlib.Path(f).stem
    old = open(f).read()
    header, oldbody = old.split('\n\n---\n\n', 1)
    m = re.search(r'\*\*Landscape entry:\*\* (.*?) · \*\*Sub-category:\*\* (.*?)(?: ·|$)', header)
    tool, cat = m.group(1), m.group(2)
    variant = 'gsf' if 'Green Software Foundation variant' in header else ('member' if 'simplified (member organization)' in header else 'full')

    badge_lines = [l for l in oldbody.splitlines() if l.strip().startswith('[![Green Software Landscape:')]
    assert len(badge_lines) == 3, (f, badge_lines)
    preview, host, shields = badge_lines
    m = re.search(r'It is also listed under (.*?), so other badges may fit as well\.', oldbody)
    seconds = m.group(1) if m else None
    m = re.search(r'It was added to the landscape in \[landscape#\d+\]\([^)]+\)\.', oldbody)
    added = m.group(0) if m else None
    m = re.search(r'We already mentioned the badge in .*?repository\.', oldbody)
    gokube = m.group(0) if m else None
    benefit = BENEFITS[stem]

    if variant == 'full':
        intro = (
            f"Hi!\nThe [Green Software Landscape]({LANDS}) is an open-source directory of tools that help "
            "developers understand and reduce the environmental impact of software. We at the [Bundesverband "
            f"Green Software]({ORG}), a German non-profit association with more than 30 member companies, "
            "maintain it. The landscape data and site configuration live in the "
            f"[bundesverband-green-software/landscape]({REPO}) repository."
        )
        p2 = full_listing_para(tool, cat, benefit, seconds, added)
        parts = [intro, p2, badge_para(tool, cat, gokube)]
    elif variant == 'gsf':
        assert gokube is None and added is None, f
        intro = (
            f"Hi!\nThe [Green Software Landscape]({LANDS}) is an open-source directory of tools that help "
            "developers understand and reduce the environmental impact of software. We at the [Bundesverband "
            f"Green Software]({ORG}), a German non-profit association with more than 30 member companies, "
            "maintain it. The landscape data and site configuration live in the "
            f"[bundesverband-green-software/landscape]({REPO}) repository."
        )
        p3 = full_listing_para(tool, cat, benefit, seconds, added)
        parts = [intro, GSF_PARA, p3, badge_para(tool, cat, gokube)]
    else:  # member simplified
        assert gokube is None, f
        p1 = (
            f"Hi! {tool} is listed in the [Green Software Landscape]({LANDS}) under **{cat}**."
        )
        if seconds:
            p1 += f" It is also listed under {seconds}, so other badges may fit as well."
        if added:
            p1 += ' ' + added
        p2 = (
            "Inclusion in the landscape is a directory listing, not a certification or an assessment of a "
            f"tool's impact. We list {tool} because it fits the **{cat}** sub-category and {benefit}."
        )
        parts = [p1, p2, badge_para(tool, cat, gokube)]

    body = '\n\n'.join(parts) + '\n\n' + preview + '\n\n' + snippets(host, shields) + '\n\n' + closing(tool, gokube) + '\n'
    open(f, 'w').write(header + '\n\n---\n\n' + body)
    bodies[stem] = body

# Keep the issue draft's CodeCarbon example in sync.
issue_path = BASE / 'landscape-issue-draft.md'
issue = open(issue_path).read()
cc = bodies['mlco2__codecarbon'].rstrip('\n')
issue = re.sub(
    r'(Example: CodeCarbon\n\n````markdown\n).*?(\n````)',
    lambda m: m.group(1) + cc + m.group(2),
    issue, count=1, flags=re.S,
)
open(issue_path, 'w').write(issue)
print('updated', len(files), 'drafts and issue draft')
