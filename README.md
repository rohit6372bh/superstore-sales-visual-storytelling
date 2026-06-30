# Task 2: Data Visualization and Storytelling — Superstore Sales

## Objective
Build a set of charts that tell a clear, business-focused story about sales performance, then package them into a visual report.

## Tools used
Tableau and Power BI are desktop-only paid/licensed tools, so per the "no paid tools" guideline this was built with the free, scriptable equivalent: **Python (pandas, matplotlib, seaborn, reportlab)**. The same design principles (right chart for the data, minimal clutter, clear takeaways) apply regardless of tool.

## Dataset
`superstore_sample.csv` — a synthetic Superstore-style sales dataset (3,000 orders, 2022–2024) generated to mirror the structure and known patterns of the classic Sample Superstore dataset: Region, State, Segment, Category, Sub-Category, Quantity, Sales, Discount, Profit, Ship Mode.

## Files in this repo
- `superstore_sample.csv` — the dataset
- `build_report.py` — script that generates all charts and the PDF report
- `chart1_sales_trend.png` … `chart6_subcategory_profit.png` — individual chart exports
- `Superstore_Visual_Story.pdf` — final visual report / storyboard
- `README.md` — this file

## Process
1. **Chose chart types deliberately**: line chart for trend over time, bar charts for category/region comparisons, scatter plot for a relationship (discount vs. margin), pie chart only where there were just 3 simple parts-of-a-whole (segment share).
2. **Reduced clutter**: muted color palette (one accent color, one alert color for losses, grey for neutral), no gridlines, no 3D effects, no unnecessary legends.
3. **Added context to every chart**: each chart in the PDF carries a one-line "insight" caption explaining what it means for the business, not just what it shows.
4. **Built a summary/storyboard page** up front with the executive summary and recommended actions, so a reader can get the story in 30 seconds without flipping through every chart.

## Key insights found
- Furniture has solid sales but is **net unprofitable** (~-$12.4K), almost entirely due to discounting.
- Profit margin turns negative once discounts exceed roughly **20%** — a clear, actionable policy threshold.
- **West** region leads in total sales; Technology leads in total profit.
- **Bookcases** and **Tables** are the specific sub-categories driving Furniture's losses.

## How to reproduce
```bash
pip install pandas matplotlib seaborn reportlab
python build_report.py
```

---

## Interview Questions & Answers

**1. What is the importance of data visualization?**
Visualization turns raw numbers into patterns a person can recognize in seconds — trends, outliers, comparisons — that would take much longer to spot in a table. It speeds up decision-making, makes findings easier to communicate to non-technical stakeholders, and helps surface issues (like Furniture's hidden loss in this report) that summary statistics alone can hide.

**2. When do you use a pie chart vs bar chart?**
Pie charts work only when there are a small number of categories (ideally ≤5) that sum to a meaningful whole, like the 3-segment customer split in this report. Bar charts are better almost everywhere else — they're easier to read precisely, scale to more categories, and don't distort perception the way pie slices can when values are close together.

**3. How do you make visualizations more engaging?**
Lead with the takeaway, not just the data — a chart title or annotation that states the insight directly ("Furniture is losing money") engages people faster than a generic label. Other techniques: highlight the one data point that matters with color while greying out the rest, keep formatting consistent across a deck, and remove anything that doesn't serve the message (extra gridlines, unnecessary 3D, decorative colors).

**4. What is data storytelling?**
Data storytelling is structuring an analysis the way you'd structure a narrative: a clear question, supporting evidence (charts), and a conclusion that drives action — rather than just presenting a series of disconnected charts. It typically follows a "context → insight → so what" arc, similar to how the summary page in this report sets up the recommended actions before the supporting charts are shown.

**5. How do you avoid misleading visualizations?**
Always start bar chart axes at zero, use consistent scales when comparing charts, avoid 3D effects that distort proportions, label axes and units clearly, and choose chart types that actually fit the data shape (e.g., not using a pie chart for a metric that doesn't sum to 100%). Also: show enough context (e.g., total counts, not just percentages) so a viewer can judge significance, not just direction.

**6. What are best practices in dashboard design?**
Keep the most important metric or chart in the top-left (where attention naturally goes first), group related charts together, use a limited and consistent color palette, avoid clutter and unnecessary chart types, make filters intuitive, and always provide context (titles, units, time periods) so a chart can be understood without a verbal explanation.

**7. What tools have you used for visualization?**
For this task: Python (matplotlib, seaborn) for chart generation and reportlab for assembling the final PDF report, as a free alternative to Tableau/Power BI. The same workflow and principles — right chart, minimal clutter, clear insights — transfer directly to Tableau or Power BI if/when those tools are available.
