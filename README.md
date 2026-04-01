# VTI vs VXUS Stock Chart Generator

A robust Python script utilizing `matplotlib` and `yfinance` to automatically fetch high-resolution historical stock data for VTI and VXUS, parse out non-trading gaps (nights, weekends), and generate a continuous, visually stunning comparative chart.

## Features
- **High-Resolution Data**: Downloads 5-minute interval data and resamples cleanly to 10-minute segments.
- **Smart Splicing**: Intelligently removes inactive market hours so you don't end up with massive, jagged flatlines in the chart overnight. 
- **Modern Aesthetics**: Utilizes custom hex colors, bounding box limits, transparent lines, and distinct daily vertical separators to look professional and dashboard-ready.
- **Dynamic Date Filtering**: Fully leverages CLI arguments to specify exactly how many trading days or explicit date ranges you wish to inspect.

## Getting Started

### Prerequisites

You simply need Python 3 installed. Start by installing the required Python packages via the provided `requirements.txt`:

```bash
pip install -r requirements.txt
```

### Basic Usage

Run the script without any arguments to generate a chart using the default timeframe (the past 1 month of trading data):

```bash
python3 stock_chart.py
```

Upon success, this will generate a crisp `vti_vxus_chart.png` image file within the same directory.

## Command-Line Arguments (Flags)

You can customize your data query using the following helpful arguments:

| Flag | Description | Example |
|------|-------------|---------|
| `--days` | Specifies the exact number of active **trading days** to fetch. It intelligently jumps over weekends and holidays backward in time to guarantee exactly 'X' days are charted. | `--days 10` |
| `--start` | Provide a specific starting date (`YYYY-MM-DD`) to fetch data from. | `--start 2024-03-01` |
| `--end` | Provide a specific ending date (`YYYY-MM-DD`). Optional; if omitted alongside `--start`, it defaults to today. | `--end 2024-03-15` |

*(Note: High frequency 5m/10m intraday data from Yahoo Finance is generally restricted to a maximum history of roughly 60 calendar days backward.)*

## Examples

**1. Fetch the last 14 trading days:**
```bash
python3 stock_chart.py --days 14
```

**2. Fetch a specific date range:**
```bash
python3 stock_chart.py --start 2024-02-15 --end 2024-02-28
```

**3. Fetch from a specific date directly until the current day:**
```bash
python3 stock_chart.py --start 2024-03-05
```
