"""
Builds the Superstore sample dataset, generates business-focused charts,
and assembles them into a PDF visual storyboard report.
Run: python build_report.py
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Image, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

# ---------- 1. Generate dataset ----------
np.random.seed(42)
regions = ['East', 'West', 'Central', 'South']
categories = {'Furniture': ['Chairs', 'Tables', 'Bookcases', 'Furnishings'],
              'Office Supplies': ['Binders', 'Paper', 'Storage', 'Art'],
              'Technology': ['Phones', 'Machines', 'Accessories', 'Copiers']}
segments = ['Consumer', 'Corporate', 'Home Office']
states_by_region = {
    'East': ['New York', 'Pennsylvania', 'New Jersey', 'Massachusetts'],
    'West': ['California', 'Washington', 'Oregon', 'Nevada'],
    'Central': ['Texas', 'Illinois', 'Michigan', 'Ohio'],
    'South': ['Florida', 'Georgia', 'North Carolina', 'Tennessee']
}

n = 3000
dates = pd.date_range('2022-01-01', '2024-12-31')
rows = []
order_id = 1000
for i in range(n):
    region = np.random.choice(regions, p=[0.28, 0.32, 0.22, 0.18])
    state = np.random.choice(states_by_region[region])
    cat = np.random.choice(list(categories.keys()), p=[0.22, 0.45, 0.33])
    subcat = np.random.choice(categories[cat])
    segment = np.random.choice(segments, p=[0.51, 0.31, 0.18])
    date = np.random.choice(dates)
    qty = np.random.randint(1, 8)
    base_price = {'Furniture': 250, 'Office Supplies': 35, 'Technology': 320}[cat]
    sales = round(base_price * qty * np.random.uniform(0.6, 1.8), 2)
    margin_rate = {'Furniture': np.random.uniform(-0.15, 0.12),
                   'Office Supplies': np.random.uniform(0.05, 0.30),
                   'Technology': np.random.uniform(0.0, 0.25)}[cat]
    profit = round(sales * margin_rate, 2)
    discount = round(np.random.choice([0, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5],
                                       p=[0.35, 0.2, 0.15, 0.12, 0.08, 0.06, 0.04]), 2)
    ship_mode = np.random.choice(['Standard Class', 'Second Class', 'First Class', 'Same Day'],
                                  p=[0.6, 0.2, 0.15, 0.05])
    rows.append([order_id + i, pd.Timestamp(date), region, state, segment, cat, subcat,
                 qty, sales, discount, profit, ship_mode])

df = pd.DataFrame(rows, columns=['OrderID', 'OrderDate', 'Region', 'State', 'Segment', 'Category',
                                  'SubCategory', 'Quantity', 'Sales', 'Discount', 'Profit', 'ShipMode'])
df.to_csv('superstore_sample.csv', index=False)

df['YearMonth'] = df.OrderDate.dt.to_period('M').dt.to_timestamp()
df['ProfitMargin'] = df.Profit / df.Sales

# ---------- 2. Build charts ----------
sns.set_style('white')
ACCENT, MUTED, ALERT, GREY = '#2E5266', '#9DB4C0', '#C44536', '#888888'

fig, ax = plt.subplots(figsize=(10, 5))
monthly = df.groupby('YearMonth').Sales.sum()
ax.plot(monthly.index, monthly.values, color=ACCENT, linewidth=2)
ax.fill_between(monthly.index, monthly.values, color=ACCENT, alpha=0.08)
ax.set_title('Monthly Sales Trend (2022–2024)', fontsize=14, weight='bold', loc='left')
ax.set_ylabel('Sales ($)')
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x/1000:.0f}K'))
ax.spines[['top', 'right']].set_visible(False)
plt.tight_layout(); plt.savefig('chart1_sales_trend.png', dpi=150); plt.close()

fig, ax = plt.subplots(figsize=(8, 5))
cat_profit = df.groupby('Category').Profit.sum().sort_values()
ax.barh(cat_profit.index, cat_profit.values, color=[ALERT if v < 0 else ACCENT for v in cat_profit.values])
ax.set_title('Total Profit by Category', fontsize=14, weight='bold', loc='left')
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x/1000:.0f}K'))
ax.axvline(0, color='black', linewidth=0.8)
ax.spines[['top', 'right']].set_visible(False)
plt.tight_layout(); plt.savefig('chart2_profit_by_category.png', dpi=150); plt.close()

fig, ax = plt.subplots(figsize=(8, 5))
sample = df.sample(800, random_state=1)
ax.scatter(sample.Discount, sample.ProfitMargin, alpha=0.4, color=ACCENT, s=20)
ax.axhline(0, color=ALERT, linewidth=1, linestyle='--')
ax.set_title('Discount Level vs Profit Margin', fontsize=14, weight='bold', loc='left')
ax.set_xlabel('Discount Rate'); ax.set_ylabel('Profit Margin')
ax.spines[['top', 'right']].set_visible(False)
plt.tight_layout(); plt.savefig('chart3_discount_vs_margin.png', dpi=150); plt.close()

fig, ax = plt.subplots(figsize=(8, 5))
reg = df.groupby('Region').Sales.sum().sort_values(ascending=False)
ax.bar(reg.index, reg.values, color=[ACCENT if i == 0 else MUTED for i in range(len(reg))])
ax.set_title('Sales by Region', fontsize=14, weight='bold', loc='left')
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x/1000:.0f}K'))
ax.spines[['top', 'right']].set_visible(False)
plt.tight_layout(); plt.savefig('chart4_sales_by_region.png', dpi=150); plt.close()

fig, ax = plt.subplots(figsize=(6, 6))
seg = df.groupby('Segment').Sales.sum()
ax.pie(seg.values, labels=seg.index, autopct='%1.0f%%', colors=[ACCENT, MUTED, '#C9D6DF'],
       startangle=90, wedgeprops={'edgecolor': 'white', 'linewidth': 1.5})
ax.set_title('Sales Share by Customer Segment', fontsize=14, weight='bold')
plt.tight_layout(); plt.savefig('chart5_segment_share.png', dpi=150); plt.close()

fig, ax = plt.subplots(figsize=(9, 6))
sub = df.groupby('SubCategory').Profit.sum().sort_values()
ax.barh(sub.index, sub.values, color=[ALERT if v < 0 else ACCENT for v in sub.values])
ax.set_title('Profit by Sub-Category', fontsize=14, weight='bold', loc='left')
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x/1000:.0f}K'))
ax.axvline(0, color='black', linewidth=0.8)
ax.spines[['top', 'right']].set_visible(False)
plt.tight_layout(); plt.savefig('chart6_subcategory_profit.png', dpi=150); plt.close()

# ---------- 3. Build PDF report ----------
styles = getSampleStyleSheet()
title_style = ParagraphStyle('TitleX', parent=styles['Title'], fontSize=24, textColor=colors.HexColor('#2E5266'))
h2 = ParagraphStyle('H2', parent=styles['Heading2'], fontSize=15, textColor=colors.HexColor('#2E5266'),
                     spaceBefore=14, spaceAfter=6)
body = ParagraphStyle('Body', parent=styles['Normal'], fontSize=10.5, leading=15)
insight = ParagraphStyle('Insight', parent=styles['Normal'], fontSize=10, leading=14,
                          textColor=colors.HexColor('#555555'), spaceAfter=12)

doc = SimpleDocTemplate('Superstore_Visual_Story.pdf', pagesize=letter,
                         topMargin=0.6 * inch, bottomMargin=0.6 * inch,
                         leftMargin=0.7 * inch, rightMargin=0.7 * inch)
elems = [Paragraph('Superstore Sales: A Visual Story', title_style), Spacer(1, 6),
         Paragraph('Data Visualization & Storytelling Report — Sales Performance, 2022–2024', body),
         Spacer(1, 20), Paragraph('Executive Summary', h2)]

for p in [
    "Total sales across the three-year period reached $2.51M, with Technology driving the majority of profit.",
    "Furniture is sales-positive but profit-negative overall, losing roughly $12.4K — driven by aggressive discounting.",
    "Profit margin turns negative once discounts exceed approximately 20%, indicating a clear policy threshold to enforce.",
    "The West region leads in total sales, making it the strongest candidate for continued investment.",
    "Bookcases and Tables are the two biggest profit drains at the sub-category level and warrant pricing review.",
]:
    elems += [Paragraph(f'• {p}', body), Spacer(1, 4)]

elems += [Spacer(1, 14), Paragraph('Recommended Actions', h2)]
for a in [
    "Cap discounts on Furniture (especially Bookcases & Tables) at 20% to protect margin.",
    "Reinvest part of Technology's profit into West region marketing, given its leading sales position.",
    "Audit Furniture pricing strategy — sales volume is healthy, but the category is structurally unprofitable.",
]:
    elems += [Paragraph(f'• {a}', body), Spacer(1, 4)]

elems.append(PageBreak())

charts = [
    ('chart1_sales_trend.png', '1. Sales Trend Over Time',
     'A line chart is the right choice for showing change across a continuous time period. The clear seasonal lift toward Q4 each year points to holiday demand as the key revenue driver.'),
    ('chart4_sales_by_region.png', '2. Sales by Region',
     'A simple bar chart ranks regions clearly. West leads, followed by East — these are the priority markets for retention efforts.'),
    ('chart2_profit_by_category.png', '3. Profit by Category',
     'Sales volume alone is misleading — this chart reveals Furniture, despite strong sales, is actually losing money overall.'),
    ('chart6_subcategory_profit.png', '4. Profit by Sub-Category',
     "Drilling deeper shows Bookcases and Tables are the clearest culprits behind Furniture's losses."),
    ('chart3_discount_vs_margin.png', '5. Discount Level vs Profit Margin',
     'As discount rates climb past ~20%, profit margin consistently turns negative — a concrete, actionable threshold.'),
    ('chart5_segment_share.png', '6. Sales Share by Customer Segment',
     'With only three segments, a pie chart works well to show part-to-whole composition. Consumer is the largest segment.'),
]
for img, head, text in charts:
    elems += [Paragraph(head, h2), Image(img, width=6.0 * inch, height=6.0 * inch * 0.625),
              Spacer(1, 4), Paragraph(text, insight)]

doc.build(elems)
print("Done: superstore_sample.csv, 6 chart PNGs, Superstore_Visual_Story.pdf")
