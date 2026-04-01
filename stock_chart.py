#!/usr/bin/env python3
import yfinance as yf
import matplotlib.pyplot as plt
import pandas as pd
import argparse
import datetime

def main():
    parser = argparse.ArgumentParser(description="Generate a stock comparison chart for VTI and VXUS.")
    parser.add_argument('--days', type=int, help="Number of recent trading days to fetch")
    parser.add_argument('--start', type=str, help="Start date (YYYY-MM-DD)")
    parser.add_argument('--end', type=str, help="End date (YYYY-MM-DD)")
    args = parser.parse_args()
    
    tickers = ['VTI', 'VXUS']
    
    if args.start:
        start_date = args.start
        end_date = args.end if args.end else datetime.date.today().strftime('%Y-%m-%d')
        print(f"Fetching data from {start_date} to {end_date} for {', '.join(tickers)}...")
        data = yf.download(tickers, start=start_date, end=end_date, interval="5m")
    elif args.days:
        # Get enough calendar days to ensure we have args.days *trading* days
        calendar_days_to_fetch = int(args.days * 1.5) + 10 
        end_date = datetime.date.today() + datetime.timedelta(days=1)
        start_date = end_date - datetime.timedelta(days=calendar_days_to_fetch)
        print(f"Fetching data for the past {args.days} trading days for {', '.join(tickers)}...")
        
        data = yf.download(tickers, start=start_date.strftime('%Y-%m-%d'), end=end_date.strftime('%Y-%m-%d'), interval="5m")
        if not data.empty:
            unique_dates = pd.Series(data.index.date).unique()
            if len(unique_dates) > args.days:
                first_date_to_keep = unique_dates[-args.days]
                data = data[data.index.date >= first_date_to_keep]
    else:
        print(f"Fetching data for the past 1 month for {', '.join(tickers)}...")
        data = yf.download(tickers, period="1mo", interval="5m")
    
    # Resample to 10 minutes and drop empty bins (which removes after-hours and weekends)
    data = data.resample('10min').mean().dropna(how='all')
    
    if data.empty:
        print("Failed to fetch data, or no data available for this timeframe.")
        return
        
    print("Data fetched successfully. Plotting the chart...")
    
    # Setup the plot with nicer aesthetics
    fig, ax = plt.subplots(figsize=(14, 7))
    fig.patch.set_facecolor('#f8f9fa')
    ax.set_facecolor('#f8f9fa')
    
    # Calculate cumulative percentage movement relative to the first recorded price
    vti_pct_change = (data['Close']['VTI'] / data['Close']['VTI'].iloc[0] - 1) * 100
    vxus_pct_change = (data['Close']['VXUS'] / data['Close']['VXUS'].iloc[0] - 1) * 100
    
    # Colors
    c_vti = '#2563eb' # Royal Blue
    c_vxus = '#16a34a' # Green
    
    # Use continuous integer x-values to eliminate gaps caused by closed market hours
    x_coords = range(len(data))
    
    # Plot the percentage changes
    ax.plot(x_coords, vti_pct_change, label='VTI', color=c_vti, linewidth=2.0)
    ax.plot(x_coords, vxus_pct_change, label='VXUS', color=c_vxus, linewidth=2.0)
    
    # Add labels, title and grid
    ax.set_title('VTI vs VXUS Percent Movement', fontsize=18, fontweight='bold', color='#1f2937', pad=20)
    
    unique_dates_list = pd.Series(data.index.date).unique()
    ax.set_xlabel(f'Trading Day (1-{len(unique_dates_list)})', fontsize=14, color='#374151', labelpad=15)
    ax.set_ylabel('Percentage Change (%)', fontsize=14, color='#374151', labelpad=15)
    
    # Find the integer indices where each new day starts for x-axis ticks
    tick_positions = []
    tick_labels = []
    previous_date = None
    
    for idx, timestamp in enumerate(data.index):
        current_date = timestamp.date()
        if current_date != previous_date:
            tick_positions.append(idx)
            tick_labels.append(str(len(tick_labels) + 1))
            # Distinct vertical line separating the days
            ax.axvline(x=idx, color='#d1d5db', linestyle='--', alpha=0.7, linewidth=1)
            previous_date = current_date
            
    ax.set_xticks(tick_positions)
    ax.set_xticklabels(tick_labels, rotation=0, color='#4b5563')
    ax.tick_params(axis='y', colors='#4b5563')
    
    # Legend and grid
    ax.legend(loc='upper left', fontsize=12, frameon=True, shadow=True, fancybox=True, edgecolor='#d1d5db')
    ax.grid(True, linestyle='-', alpha=0.3, color='#9ca3af')
    
    # Hide top and right spines for a cleaner look
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color('#d1d5db')
    ax.spines['bottom'].set_color('#d1d5db')
    
    # Save the chart to a file
    output_filename = 'vti_vxus_chart.png'
    fig.tight_layout()
    fig.savefig(output_filename, dpi=300, facecolor=fig.get_facecolor(), edgecolor='none', bbox_inches='tight')
    print(f"Done! Created chart: {output_filename}")

if __name__ == "__main__":
    main()
