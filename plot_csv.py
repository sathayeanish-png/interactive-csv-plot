import argparse
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go


def create_plot(csv_path: Path, output_path: Path) -> go.Figure:
    data = pd.read_csv(csv_path)
    if len(data.columns) < 2:
        raise ValueError("The CSV must contain at least two columns.")

    x_column, y_column = data.columns[:2]
    x = pd.to_numeric(data[x_column], errors="coerce")
    y = pd.to_numeric(data[y_column], errors="coerce")
    valid = x.notna() & y.notna()
    x = x[valid]
    y = y[valid]

    if y.empty:
        raise ValueError("The first two CSV columns contain no numeric data.")

    minimum = y.min()
    maximum = y.max()
    average = y.mean()

    figure = go.Figure(
        go.Scatter(
            x=x,
            y=y,
            mode="lines",
            name=y_column,
            hovertemplate=(
                f"<b>{x_column}</b>: %{{x:.12g}}<br>"
                f"<b>{y_column}</b>: %{{y:.12g}}<extra></extra>"
            ),
        )
    )

    figure.update_layout(
        title={
            "text": f"{csv_path.name} - Interactive Plot",
            "x": 0.5,
            "xanchor": "center",
        },
        xaxis_title=x_column,
        yaxis_title=y_column,
        template="plotly_white",
        hovermode="x unified",
        dragmode="zoom",
        legend={"orientation": "h", "y": 1.02},
        annotations=[
            {
                "xref": "paper",
                "yref": "paper",
                "x": 0.02,
                "y": 0.98,
                "text": (
                    f"<b>{y_column} Statistics</b><br>"
                    f"Min: {minimum:.10f}<br>"
                    f"Max: {maximum:.10f}<br>"
                    f"Avg: {average:.10f}"
                ),
                "showarrow": False,
                "align": "left",
                "bgcolor": "rgba(255,255,255,0.95)",
                "bordercolor": "#9aa0a6",
                "borderwidth": 1,
                "font": {"family": "monospace"},
            }
        ],
    )
    figure.update_xaxes(showgrid=True, gridcolor="rgba(128,128,128,0.25)")
    figure.update_yaxes(showgrid=True, gridcolor="rgba(128,128,128,0.25)")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    figure.write_html(
        output_path,
        include_plotlyjs="cdn",
        full_html=True,
    )
    return figure


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Create an interactive Plotly HTML chart from a CSV."
    )
    parser.add_argument("csv", type=Path, help="Input CSV file")
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=Path("output/trial_interactive.html"),
        help="Output HTML file",
    )
    args = parser.parse_args()
    create_plot(args.csv, args.output)
    print(f"Created interactive plot: {args.output}")


if __name__ == "__main__":
    main()
