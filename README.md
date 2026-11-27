# Interactive CSV Plot

An interactive Plotly chart generator for two-column CSV data. Hover over the
line to inspect X and Y values. The chart also displays the Y-column minimum,
maximum, and average.

## Setup

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
```

## Generate a chart

```powershell
py plot_csv.py data/trial.csv -o output/trial_interactive.html
```

The generated HTML can be opened directly in a browser.

## Project structure

```text
data/                 Source CSV files
output/               Generated interactive HTML and image files
plot_csv.py           Plot generation script
requirements.txt      Python dependencies
```
