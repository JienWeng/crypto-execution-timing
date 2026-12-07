<p align="center"><img src="docs/banner.svg" alt="Crypto execution timing: a frozen, reproducible forecast-selection study on Binance minute bars" width="100%"></p>

<p align="center">
  <img src="https://img.shields.io/badge/python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.11+">
  <img src="https://img.shields.io/badge/NumPy-2.3.5-013243?style=flat-square&logo=numpy&logoColor=white" alt="NumPy 2.3.5">
  <img src="https://img.shields.io/badge/Matplotlib-3.10.7-11557c?style=flat-square" alt="Matplotlib 3.10.7">
  <img src="https://img.shields.io/badge/licence-MIT-green?style=flat-square" alt="MIT licence">
  <img src="https://img.shields.io/badge/status-research-f59e0b?style=flat-square" alt="Status: research">
  <img src="https://img.shields.io/github/last-commit/JienWeng/crypto-execution-timing?style=flat-square" alt="Last commit">
</p>

# Crypto execution timing

**Choosing price forecasts for cryptocurrency sales.** Lai Jien Weng, Monash University.

When a holder must sell a fixed amount of a cryptocurrency before a deadline, which forecast errors actually matter for the cost of the sale? This repository holds a frozen, exactly reproducible experiment that compares four ways of choosing a price forecast, each with the same no-signal option, on public Binance minute bars for five assets. The answer is modest, and it is reported in full, including where the preferred method fails.

[Latest manuscript source](submission/forecast-selection-study/source/main.tex) · [Supporting appendices](submission/forecast-selection-study/source/appendices.tex) · [Experiment report](revisions/2026-09-20-selection/REPORT.md) · [Earlier full paper](manuscript/full/main.tex)

## At a glance

| | |
|---|---|
| **Question** | Does choosing a forecast by its economic value beat choosing it by final-price error? |
| **Data** | Binance spot one-minute bars for BTC, ETH, SOL, BNB and XRP, January to August 2026. Forty verified archives, 1,749,600 minute bars. |
| **Design** | Seven forecast candidates, four selection criteria, six monthly training, calibration and evaluation windows, 48 hypothetical orders per asset per day. |
| **Sample** | 44,160 hypothetical orders: 26,496 on the primary transfer assets (SOL, BNB, XRP) and 17,664 on the earlier BTC/ETH cohort. |
| **Inference** | 4,000 paired seven-day circular moving-block bootstrap draws. |
| **Verification** | Eight unit tests pass. An isolated rerun reproduces every study field exactly, except completion time. |
| **Status** | Revised research draft. Nothing has been submitted. |

## Key result

Frozen forecast-selection experiment, primary costs (impact 2, inventory preference 1). Units are basis points of reference notional; intervals are conditional 95% seven-day block-bootstrap intervals.

- On the primary transfer assets (SOL, BNB, XRP; 26,496 hypothetical orders), economic selection loses less than final-price MSE selection by +0.0156 bps [0.0028, 0.0318]. That is 1.56 parts per million, and SOL in March supplies about 66% of it.
- Economic selection picks the same forecast as demeaned-path MSE in all 18 transfer cells (difference exactly 0). Its edge over full-path MSE, +0.0112 bps [-0.0001, 0.0266], is not established.
- No selector beats doing nothing. Economic selection trails the no-signal baseline by -0.0048 bps [-0.0077, -0.0022]; it chose no signal in 11 of 18 cells, and all 7 non-zero choices lost to the baseline.
- On the earlier BTC/ETH cohort (17,664 orders) the advantage over final-price selection does not appear: -0.0008 bps [-0.0067, 0.0033].

<p align="center"><img src="docs/img/selector_gains.png" alt="Selector gains against the no-signal baseline, with 95% intervals, for the transfer and BTC/ETH cohorts" width="85%"></p>

Source: `revisions/2026-09-20-selection/results/study.json` and `REPORT.md`. Regenerate the chart with `python3 docs/make_readme_chart.py`. Costs are assumed, so none of this shows real trading savings.

## How the experiment works

The flow below follows `revisions/2026-09-20-selection/selection_study.py`, `reproduce.py` and `build_assets.py`.

```mermaid
flowchart TD
  A["Binance one-minute archives<br/>data/raw, 40 ZIPs with exchange CHECKSUM files"] --> B["Load and validate<br/>row checks from download_extended.py"]
  L["protocol.md<br/>SHA256 checked against protocol_lock.json"] --> C
  B --> C["Rolling windows per asset<br/>training month, calibration month, evaluation month"]
  C --> D["Fit seven forecast candidates<br/>zero, training mean, three OLS, two ridge"]
  D --> E["Calibration month<br/>constrained sale schedule for each candidate"]
  E --> F["Four selectors each fix one choice<br/>final-price MSE, full-path MSE,<br/>demeaned-path MSE, mean execution gain"]
  F --> G["Evaluation month<br/>score fixed choices against the no-signal baseline<br/>six cost scenarios"]
  G --> H["Paired seven-day block bootstrap<br/>4,000 draws"]
  H --> R[("results/<br/>study.json, fits.json,<br/>daily.csv.gz, primary_episodes.csv.gz")]
  R --> P["build_assets.py<br/>manuscript figures and tables"]
  R --> Q["docs/make_readme_chart.py<br/>README chart"]
  R -.-> V["reproduce.py<br/>isolated rerun, exact comparison"]
```

Every selection is fixed before evaluation prices are scored, and a run refuses to overwrite an existing results directory.

## Follow-up: price versus liquidity

[New price-versus-liquidity pilot](revisions/2026-09-21-research-direction/README.md): code, CC0 order-book samples and results. Five evaluation dates; forecast superiority is not established.

<p align="center"><img src="revisions/2026-09-21-research-direction/figures/study_design.png" alt="Pilot design: reference, price-only, liquidity-only and combined forecasts compared on held-out execution costs" width="70%"></p>

A later check of Hyperliquid order-event data is recorded in [`DATA_GATE.md`](revisions/2026-09-22-hyperliquid-validation/DATA_GATE.md); no execution-policy outcomes were evaluated there.

## Reproduce

Python 3.11+, from the repository root:

```bash
python3 -m pip install -r requirements.txt
OPENBLAS_NUM_THREADS=1 python3 -m unittest discover -s revisions/2026-09-20-selection -p 'test*.py'
OPENBLAS_NUM_THREADS=1 python3 revisions/2026-09-20-selection/reproduce.py
python3 revisions/2026-09-20-selection/build_assets.py
```

Forty archived Binance minute-bar files and checksums are included for BTC, ETH, SOL, BNB and XRP, January to August 2026. [Data provenance](data/README.md). The frozen experiment evaluates 44,160 hypothetical orders. Economic selection loses less than final-price selection on the transfer assets, but matches the simpler demeaned-path selector and loses against the no-signal baseline. Costs are assumed; the historical test does not establish real trading savings.

## Project structure

```text
crypto-execution-timing/
├── data/                                   Binance archives, checksums, manifests, CC0 order-book samples
├── revisions/
│   ├── 2026-09-19/                         extended data download and original-seed reproduction
│   ├── 2026-09-20-selection/               frozen forecast-selection experiment (current result)
│   ├── 2026-09-21-research-direction/      price-versus-liquidity pilot
│   └── 2026-09-22-hyperliquid-validation/  Hyperliquid order-event data gate
├── submission/                             manuscript sources for both studies
├── manuscript/full/                        earlier full paper and figures
├── results/, analysis/                     outputs of the earlier study
├── docs/                                   README banner, chart and chart script
├── *.py                                    earlier study code: execution model, OU baseline, empirical study, tests
├── requirements.txt
└── CITATION.cff
```

## Tech stack

- **Language:** Python 3.11+
- **Numerics:** NumPy 2.3.5 for fitting, constrained optimisation and the bootstrap
- **Figures:** Matplotlib 3.10.7
- **Tests:** standard-library `unittest`
- **Manuscript:** LaTeX sources with BibTeX references

## Citation and contact

Citation metadata is in [`CITATION.cff`](CITATION.cff). PDFs remain local. Nothing has been submitted. Contact: lai.jienweng@monash.edu

## Licence

Code is released under the [MIT License](LICENSE). Exchange data in `data/` remain subject to their providers' terms; see [data provenance](data/README.md).
