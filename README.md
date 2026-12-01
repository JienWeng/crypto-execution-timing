# Crypto execution timing

**Choosing price forecasts for cryptocurrency sales.** Lai Jien Weng, Monash University.

[Latest manuscript source](submission/forecast-selection-study/source/main.tex) · [Supporting appendices](submission/forecast-selection-study/source/appendices.tex) · [Experiment report](revisions/2026-09-20-selection/REPORT.md) · [Earlier full paper](manuscript/full/main.tex)

[New price-versus-liquidity pilot](revisions/2026-09-21-research-direction/README.md): code, CC0 order-book samples and results. Five evaluation dates; forecast superiority is not established.

## Key result

Frozen forecast-selection experiment, primary costs (impact 2, inventory preference 1). Units are basis points of reference notional; intervals are conditional 95% seven-day block-bootstrap intervals.

- On the primary transfer assets (SOL, BNB, XRP; 26,496 hypothetical orders), economic selection loses less than final-price MSE selection by +0.0156 bps [0.0028, 0.0318]. That is 1.56 parts per million, and SOL in March supplies about 66% of it.
- Economic selection picks the same forecast as demeaned-path MSE in all 18 transfer cells (difference exactly 0). Its edge over full-path MSE, +0.0112 bps [-0.0001, 0.0266], is not established.
- No selector beats doing nothing. Economic selection trails the no-signal baseline by -0.0048 bps [-0.0077, -0.0022]; it chose no signal in 11 of 18 cells, and all 7 non-zero choices lost to the baseline.
- On the earlier BTC/ETH cohort (17,664 orders) the advantage over final-price selection does not appear: -0.0008 bps [-0.0067, 0.0033].

![Selector gains against the no-signal baseline](docs/img/selector_gains.png)

Source: `revisions/2026-09-20-selection/results/study.json` and `REPORT.md`. Regenerate the chart with `python3 docs/make_readme_chart.py`. Costs are assumed, so none of this shows real trading savings.

## Reproduce

Python 3.11+, from the repository root:

```bash
python3 -m pip install -r requirements.txt
OPENBLAS_NUM_THREADS=1 python3 -m unittest discover -s revisions/2026-09-20-selection -p 'test*.py'
OPENBLAS_NUM_THREADS=1 python3 revisions/2026-09-20-selection/reproduce.py
python3 revisions/2026-09-20-selection/build_assets.py
```

Forty archived Binance minute-bar files and checksums are included for BTC, ETH, SOL, BNB and XRP, January–August 2026. [Data provenance](data/README.md). The frozen experiment evaluates 44,160 hypothetical orders. Economic selection loses less than final-price selection on the transfer assets, but matches the simpler demeaned-path selector and loses against the no-signal baseline. Costs are assumed; the historical test does not establish real trading savings.

PDFs remain local. Nothing has been submitted. Contact: lai.jienweng@monash.edu

## Licence

Code is released under the [MIT License](LICENSE). Exchange data in `data/` remain subject to their providers' terms; see [data provenance](data/README.md).
