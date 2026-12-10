# ESILV MarketPulse - Team G03-T10

<p align="center">
  <img
    src="https://www.itii-pdl.com/wp-content/uploads/2024/11/logo_esilv_couleur.jpg?ver=1733410620"
    alt="ESILV - De Vinci Higher Education"
    width="100"
  />
</p>

![Course: MESIFI472326](https://img.shields.io/badge/course-MESIFI472326-1f6feb.svg)
![ESILV A4](https://img.shields.io/badge/ESILV-A4-111827.svg)
![Python](https://img.shields.io/badge/Python-3.x-3776AB.svg)
![Labs](https://img.shields.io/badge/labs-12-2ea44f.svg)

## What is MarketPulse?

MarketPulse is the teaching project of the **ESILV A4 - Python, Git, Linux** module (course MESIFI472326).
It acquires market data from a provider, normalizes it to one canonical row format
(`date, ticker, open, high, low, close, volume`), compares one instrument with its benchmark,
and shows the same result in the terminal and in a Dash dashboard.

```text
Provider (CSV / Yahoo Finance / Bloomberg)
        |
        v
Canonical rows  ->  analytics.py  ->  build_market_snapshot()  (src/main.py)
                                            |
                              +-------------+-------------+
                              v                           v
                   Terminal (src/main.py)      Dash (src/dashboard.py)
```

## Final configuration

| Item | Value |
|---|---|
| Instrument | AAPL - Apple Inc. |
| Benchmark | SP500 - S&P 500 |
| Lookback | 1 month |
| Interval | Daily |
| Provider (final run) | **Bloomberg stage, access mode `APPROVED_SAMPLE`** |

**Honest note on the data.** The final run uses the instructor-approved Bloomberg sample file
(`data/sample/bloomberg_reference_sample.json`), normalized by `src/providers/bloomberg_provider.py`.
This is **not** a LIVE Bloomberg run: `APPROVED_SAMPLE` is not LIVE Bloomberg evidence, and the values
are illustrative teaching data, not certified market observations.
The Yahoo Finance provider (`src/providers/yahoo_provider.py`, via `yfinance`) is implemented but is not the final mode.

## Installation

Open a terminal at the **root of the repository** (in Codespaces: `/workspaces/esilv-marketpulse-g03-t10`).

```bash
python -m pip install -r requirements.txt
```

Direct dependencies: `yfinance`, `dash`, `plotly`.

## Run

Terminal:

```bash
python src/main.py
```

Dashboard:

```bash
python src/dashboard.py
```

Then open <http://127.0.0.1:8050> (in Codespaces: tab **Ports** -> port `8050` -> globe icon).
Stop the server with `Ctrl+C`.

Expected terminal output with the final configuration:

```text
=== MarketPulse - Instrument vs Benchmark ===

Provider    : bloomberg
Access mode : APPROVED_SAMPLE
Period      : 1 month
Interval    : Daily

Instrument
AAPL - Apple Inc.
Market       : NASDAQ
Observations : 21
First date   : 2026-09-01
Last date    : 2026-09-30
First close  : 250.00 USD
Last close   : 266.20 USD

Benchmark
SP500 - S&P 500
Market       : US
Observations : 21
First date   : 2026-09-01
Last date    : 2026-09-30
First close  : 6600.00
Last close   : 6742.00

Aligned sessions     : 21
AAPL return          : +6.48%
SP500 return         : +2.15%
Relative performance : +4.33 pts
Base 100 AAPL        : 100.00 -> 106.48
Base 100 SP500       : 100.00 -> 102.15
```

The dashboard shows the provider and access mode, the instrument, the benchmark, the lookback and interval,
the instrument return, the benchmark return, the relative performance, and one base-100 chart with both series.

**Common error:** `can't open file '.../src/main.py'` means the command was not run from the repository root.
Run `pwd` to check, then `cd /workspaces/esilv-marketpulse-g03-t10`.

## Code structure

```text
src/
├── main.py                      # orchestration, build_market_snapshot(), terminal output
├── analytics.py                 # alignment, period return, base 100, relative performance
├── dashboard.py                 # Dash presentation, consumes the snapshot only
└── providers/
    ├── yahoo_provider.py        # Yahoo Finance acquisition + normalization
    └── bloomberg_provider.py    # Bloomberg stage (APPROVED_SAMPLE) + normalization
data/sample/                     # teaching data (CSV / JSON) and Bloomberg approved sample
docs/BLOOMBERG_FIELD_MAPPING.md  # Bloomberg field mapping (TD09)
```

The design principle: acquire once, normalize once, calculate once, present many times.
The provider is selected with the `PROVIDER` constant in `src/main.py` (`"bloomberg"`, `"yahoo"` or `"csv"`).
`config/settings.yml` documents the configuration but is not parsed by the code.

## Environment constraints

- Python 3.x; tested in GitHub Codespaces.
- `pip install` needs access to the Python package index.
- `APPROVED_SAMPLE` mode works offline once dependencies are installed. A LIVE Bloomberg run needs the
  authorized Bloomberg environment and is not required to reproduce this project.
- The `yahoo` provider needs an internet connection.

## Git workflow and evidence

One team = one shared repository. Work goes through a feature branch, a Pull Request, a review by another
team member, then a merge into `main`. See [CONTRIBUTING.md](CONTRIBUTING.md) and [TEAM.md](TEAM.md).

Evidence for the checkpoints is stored per student in:

```text
evidence/checkpoint-a/<github-username>/
evidence/checkpoint-b/<github-username>/
evidence/checkpoint-c/<github-username>/
```

The evidence contract is described in [docs/04_CHECKPOINTS_AND_EVIDENCE.md](docs/04_CHECKPOINTS_AND_EVIDENCE.md).

## Security

No password, API key, token, SSH key or Bloomberg credential is committed to this repository.

---

**Course:** MESIFI472326 - Python, Git, Linux  
**School:** ESILV - A4  
**Use case:** MarketPulse - Multi-Source Financial Market Data Dashboard
## CI

Each pull request runs two jobs from `.github/workflows/ci.yml`: `lint` (ruff) then `test` (pytest).
`main` is protected, a PR can only be merged when both are green.
After a merge, `.github/workflows/release.yml` runs the CI again and `scripts/next_version.sh`
creates the next tag from the commit message (`feat:` = minor, `fix:` = patch, `docs:`/`ci:`/`test:` = no tag).
