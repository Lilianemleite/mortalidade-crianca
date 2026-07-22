import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.ticker import FuncFormatter
import warnings
warnings.filterwarnings('ignore')

# Set style for better-looking plots
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (14, 8)
plt.rcParams['font.size'] = 10

filename = 'Mortalidade Hospital da Criança São Luis 2024 a 2026.xlsx'

try:
    xls = pd.ExcelFile(filename)
    print("Available sheets:", xls.sheet_names)
except FileNotFoundError:
    print(f"Error: File '{filename}' not found")
    exit()

# ============================================================================
# SECTION 1: CAUSE OF DEATH ANALYSIS
# ============================================================================
print("\n" + "="*70)
print("SECTION 1: CAUSE OF DEATH ANALYSIS")
print("="*70)

try:
    df_causa = pd.read_excel(filename, sheet_name='causa do óbito ')
    df_causa_clean = df_causa.iloc[7:].copy()
    df_causa_clean.columns = ['Causa', '2024', '2025', '2026', 'Total']
    
    # Convert to numeric
    for col in ['2024', '2025', '2026', 'Total']:
        df_causa_clean[col] = pd.to_numeric(df_causa_clean[col], errors='coerce').fillna(0).astype(int)
    
    # Filter valid data
    top_causes = df_causa_clean[
        (df_causa_clean['Causa'] != 'Total') & 
        (df_causa_clean['Causa'].notna()) &
        (df_causa_clean['Total'] > 0)
    ].sort_values(by='Total', ascending=False)
    
    print("\nTOP 15 CAUSES OF MORTALITY (2024-2026):")
    print("-" * 70)
    display_df = top_causes[['Causa', '2024', '2025', '2026', 'Total']].head(15).copy()
    print(display_df.to_string(index=False))
    
    # Summary statistics
    total_deaths = top_causes['Total'].sum()
    total_2024 = top_causes['2024'].sum()
    total_2025 = top_causes['2025'].sum()
    total_2026 = top_causes['2026'].sum()
    
    print(f"\n\nTOTAL DEATHS BY YEAR:")
    print(f"  2024: {total_2024}")
    print(f"  2025: {total_2025}")
    print(f"  2026: {total_2026}")
    print(f"  TOTAL: {total_deaths}")
    
    # Year-over-year change
    change_24_25 = ((total_2025 - total_2024) / total_2024 * 100) if total_2024 > 0 else 0
    change_25_26 = ((total_2026 - total_2025) / total_2025 * 100) if total_2025 > 0 else 0
    
    print(f"\nYEAR-OVER-YEAR CHANGE:")
    print(f"  2024 → 2025: {change_24_25:+.1f}%")
    print(f"  2025 → 2026: {change_25_26:+.1f}%")
    
    # Visualization 1: Top 10 causes bar chart
    fig, ax = plt.subplots(figsize=(14, 8))
    top_10 = top_causes.head(10)
    x = np.arange(len(top_10))
    width = 0.25
    
    ax.bar(x - width, top_10['2024'], width, label='2024', alpha=0.8, color='#2E86AB')
    ax.bar(x, top_10['2025'], width, label='2025', alpha=0.8, color='#A23B72')
    ax.bar(x + width, top_10['2026'], width, label='2026', alpha=0.8, color='#F18F01')
    
    ax.set_xlabel('Cause of Death', fontsize=11, fontweight='bold')
    ax.set_ylabel('Number of Deaths', fontsize=11, fontweight='bold')
    ax.set_title('Top 10 Causes of Mortality - Hospital da Criança São Luis (2024-2026)', 
                 fontsize=13, fontweight='bold', pad=20)
    ax.set_xticks(x)
    ax.set_xticklabels(top_10['Causa'].values, rotation=45, ha='right', fontsize=9)
    ax.legend(fontsize=10, loc='upper right')
    ax.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    plt.savefig('01_top_causes_comparison.png', dpi=300, bbox_inches='tight')
    print("\n✓ Saved: 01_top_causes_comparison.png")
    plt.close()
    
    # Visualization 2: Stacked bar chart
    fig, ax = plt.subplots(figsize=(12, 7))
    top_15_causes = top_causes.head(15)
    
    ax.barh(range(len(top_15_causes)), top_15_causes['2024'], label='2024', color='#2E86AB', alpha=0.8)
    ax.barh(range(len(top_15_causes)), top_15_causes['2025'], left=top_15_causes['2024'], 
            label='2025', color='#A23B72', alpha=0.8)
    ax.barh(range(len(top_15_causes)), top_15_causes['2026'], 
            left=top_15_causes['2024'] + top_15_causes['2025'], 
            label='2026', color='#F18F01', alpha=0.8)
    
    ax.set_yticks(range(len(top_15_causes)))
    ax.set_yticklabels(top_15_causes['Causa'].values, fontsize=9)
    ax.set_xlabel('Number of Deaths', fontsize=11, fontweight='bold')
    ax.set_title('Top 15 Causes of Mortality - Stacked Distribution (2024-2026)', 
                 fontsize=13, fontweight='bold', pad=20)
    ax.legend(fontsize=10, loc='lower right')
    ax.grid(axis='x', alpha=0.3)
    plt.tight_layout()
    plt.savefig('02_stacked_causes.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: 02_stacked_causes.png")
    plt.close()
    
    # Visualization 3: Pie chart of top causes (total)
    fig, ax = plt.subplots(figsize=(12, 8))
    top_8 = top_causes.head(8)
    others_total = top_causes.iloc[8:]['Total'].sum()
    
    pie_data = pd.concat([top_8[['Causa', 'Total']], 
                          pd.DataFrame({'Causa': ['Others'], 'Total': [others_total]})])
    
    colors = sns.color_palette("husl", len(pie_data))
    wedges, texts, autotexts = ax.pie(pie_data['Total'], labels=pie_data['Causa'], autopct='%1.1f%%',
                                        colors=colors, startangle=90, textprops={'fontsize': 10})
    
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
        autotext.set_fontsize(9)
    
    ax.set_title('Distribution of Mortality Causes (2024-2026)', 
                 fontsize=13, fontweight='bold', pad=20)
    plt.tight_layout()
    plt.savefig('03_mortality_distribution.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: 03_mortality_distribution.png")
    plt.close()
    
    # Visualization 4: Trend analysis over time
    fig, ax = plt.subplots(figsize=(14, 7))
    top_5 = top_causes.head(5)
    
    years = ['2024', '2025', '2026']
    for idx, row in top_5.iterrows():
        values = [row['2024'], row['2025'], row['2026']]
        ax.plot(years, values, marker='o', linewidth=2.5, markersize=8, label=row['Causa'])
    
    ax.set_xlabel('Year', fontsize=11, fontweight='bold')
    ax.set_ylabel('Number of Deaths', fontsize=11, fontweight='bold')
    ax.set_title('Trend Analysis: Top 5 Causes of Mortality (2024-2026)', 
                 fontsize=13, fontweight='bold', pad=20)
    ax.legend(fontsize=10, loc='best')
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('04_trend_analysis.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: 04_trend_analysis.png")
    plt.close()
    
    # Identify increasing/decreasing trends
    print("\n\nTREND ANALYSIS - TOP 10 CAUSES:")
    print("-" * 70)
    print(f"{'Cause':<40} {'2024':<8} {'2025':<8} {'2026':<8} {'Trend':<10}")
    print("-" * 70)
    
    for idx, row in top_causes.head(10).iterrows():
        trend_24_25 = row['2025'] - row['2024']
        trend_25_26 = row['2026'] - row['2025']
        overall_trend = "↑" if trend_25_26 > 0 else "↓" if trend_25_26 < 0 else "→"
        
        print(f"{row['Causa']:<40} {row['2024']:<8} {row['2025']:<8} {row['2026']:<8} {overall_trend:<10}")
    
except Exception as e:
    print(f"Error in cause of death analysis: {e}")

# ============================================================================
# SECTION 2: AGE GROUP ANALYSIS
# ============================================================================
print("\n\n" + "="*70)
print("SECTION 2: AGE GROUP ANALYSIS")
print("="*70)

try:
    df_fe = pd.read_excel(filename, sheet_name='Faixa Etária')
    
    def parse_fe_year(cols, year_name):
        df_y = df_fe.iloc[6:, cols].copy()
        df_y.columns = df_y.iloc[0]
        df_y = df_y.iloc[1:].dropna(subset=['Causa (CID10 3D)'])
        df_y = df_y[df_y['Causa (CID10 3D)'] != 'Total']
        
        age_cols = [c for c in df_y.columns if c not in ['Causa (CID10 3D)', 'Total']]
        for col in age_cols:
            df_y[col] = pd.to_numeric(df_y[col], errors='coerce').fillna(0)
        
        df_y['Ano'] = year_name
        return df_y, age_cols
    
    # Parse all years
    years_data = {}
    for cols, year in [(range(0, 7), '2024'), 
                       (range(8, 16), '2025'), 
                       (range(17, 24), '2026')]:
        df_year, age_cols = parse_fe_year(cols, year)
        years_data[year] = (df_year, age_cols)
    
    # Summary by age group
    print("\nMORTALITY BY AGE GROUP:")
    print("-" * 70)
    
    age_group_summary = {}
    for year in ['2024', '2025', '2026']:
        df_year, age_cols = years_data[year]
        totals = df_year[age_cols].sum()
        age_group_summary[year] = totals
        print(f"\n{year}:")
        print(totals.to_string())
    
    # Visualization 5: Age group distribution by year
    fig, axes = plt.subplots(1, 3, figsize=(18, 5))
    
    for idx, year in enumerate(['2024', '2025', '2026']):
        data = age_group_summary[year]
        axes[idx].bar(range(len(data)), data.values, color='#2E86AB', alpha=0.7, edgecolor='black')
        axes[idx].set_title(f'{year}', fontsize=12, fontweight='bold')
        axes[idx].set_xlabel('Age Group', fontsize=10, fontweight='bold')
        axes[idx].set_ylabel('Number of Deaths', fontsize=10, fontweight='bold')
        axes[idx].set_xticks(range(len(data)))
        axes[idx].set_xticklabels(data.index, rotation=45, ha='right', fontsize=9)
        axes[idx].grid(axis='y', alpha=0.3)
    
    plt.suptitle('Mortality Distribution by Age Group (2024-2026)', 
                 fontsize=14, fontweight='bold', y=1.02)
    plt.tight_layout()
    plt.savefig('05_age_groups_comparison.png', dpi=300, bbox_inches='tight')
    print("\n✓ Saved: 05_age_groups_comparison.png")
    plt.close()
    
    # Visualization 6: Age group trends (line plot)
    fig, ax = plt.subplots(figsize=(14, 7))
    
    age_data = pd.DataFrame(age_group_summary).T
    for col in age_data.columns:
        ax.plot(age_data.index, age_data[col], marker='o', linewidth=2.5, 
               markersize=8, label=col)
    
    ax.set_xlabel('Year', fontsize=11, fontweight='bold')
    ax.set_ylabel('Number of Deaths', fontsize=11, fontweight='bold')
    ax.set_title('Age Group Mortality Trends (2024-2026)', 
                 fontsize=13, fontweight='bold', pad=20)
    ax.legend(fontsize=10, loc='best', ncol=2)
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('06_age_trends.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: 06_age_trends.png")
    plt.close()
    
    # Calculate high-risk age groups
    print("\n\nHIGH-RISK AGE GROUPS (Most Deaths):")
    print("-" * 70)
    total_by_age = age_data.sum(axis=0).sort_values(ascending=False)
    print(total_by_age.to_string())
    
except Exception as e:
    print(f"Error in age group analysis: {e}")

# ============================================================================
# SECTION 3: SUMMARY STATISTICS
# ============================================================================
print("\n\n" + "="*70)
print("SECTION 3: SUMMARY STATISTICS")
print("="*70)

try:
    total_deaths_all = top_causes['Total'].sum()
    avg_deaths_per_cause = top_causes['Total'].mean()
    median_deaths = top_causes['Total'].median()
    std_dev = top_causes['Total'].std()
    
    print(f"\nOverall Statistics (Top Causes):")
    print(f"  Total Deaths: {total_deaths_all}")
    print(f"  Number of Causes: {len(top_causes)}")
    print(f"  Average Deaths per Cause: {avg_deaths_per_cause:.1f}")
    print(f"  Median Deaths per Cause: {median_deaths:.0f}")
    print(f"  Standard Deviation: {std_dev:.1f}")
    
    # Concentration analysis (Pareto principle)
    print(f"\nConcentration Analysis (Pareto Principle):")
    cumulative = top_causes['Total'].cumsum()
    cumulative_pct = (cumulative / total_deaths_all) * 100
    
    top_5_pct = cumulative_pct.iloc[4]
    top_10_pct = cumulative_pct.iloc[9] if len(cumulative_pct) > 9 else cumulative_pct.iloc[-1]
    
    print(f"  Top 5 causes account for: {top_5_pct:.1f}% of deaths")
    print(f"  Top 10 causes account for: {top_10_pct:.1f}% of deaths")
    
except Exception as e:
    print(f"Error in summary statistics: {e}")

print("\n" + "="*70)
print("Analysis complete! Charts saved as PNG files.")
print("="*70)
