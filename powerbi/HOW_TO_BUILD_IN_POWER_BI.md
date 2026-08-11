# Building the Power BI Dashboard — Taxi Trip & Revenue Analysis
### Hemanth Reddy Modugapalam · 24CPEA13 · Data Analytics Internship

Follow this start to finish and you will have a working `.pbix` file to open in front of the examiner. Allow about **20–25 minutes**.

Everything you need is in this `powerbi` folder, plus the ready-made CSV in `../dashboard/`:

| File | What it is |
|---|---|
| `../dashboard/Taxi_PowerBI_Ready.csv` | 6,220 cleaned trips — every column pre-built |
| `Internship_Report_Theme.json` | Colours matching your report figures |

> **Why this file is easy:** every derived column is pre-computed — `Hour`, `Weekday`, `DistanceBand`. You will not need to write a single line of DAX for the charts. Just drag and drop.

---

## Before you start

1. Install **Power BI Desktop** — free from the Microsoft Store, or from `powerbi.microsoft.com/desktop`. Windows only.
2. Copy this project folder somewhere easy, e.g. `C:\Internship\taxi-trip-analysis\`.

*(On a Mac: Power BI Desktop will not run. Use a Windows machine, or your college lab.)*

---

## Step 1 — Load the data
1. Open Power BI Desktop → close the splash screen.
2. **Home → Get data → Text/CSV**
3. Choose `dashboard/Taxi_PowerBI_Ready.csv` → **Load** (not Transform — the data is already clean).

## Step 2 — Apply the theme
**View → Themes → Browse for themes** → select `powerbi/Internship_Report_Theme.json`.

Your visuals now use the same blue and orange as your report.

## Step 3 — Sort the bands correctly
Distance bands must not sort alphabetically.

1. **Table view** (left side) → click the `DistanceBand` column.
2. **Column tools → Sort by column → `DistanceBandNo`**
3. Repeat for `Weekday` → sort by `WeekdayNo`.

*This is the step most people forget. Without it your chart reads "1 - 3 miles, 10+ miles, 3 - 5 miles…"*

## Step 4 — Create four measures
**Home → New measure** (once for each; paste and press Enter):

```dax
Total Trips = COUNTROWS('Taxi_PowerBI_Ready')
```
```dax
Total Revenue = SUM('Taxi_PowerBI_Ready'[TotalPaid])
```
```dax
Average Fare = AVERAGE('Taxi_PowerBI_Ready'[Fare])
```
```dax
Tip Pct of Fare =
DIVIDE(
    CALCULATE(SUM('Taxi_PowerBI_Ready'[Tip]), 'Taxi_PowerBI_Ready'[PaymentMethod] = "Credit Card"),
    CALCULATE(SUM('Taxi_PowerBI_Ready'[Fare]), 'Taxi_PowerBI_Ready'[PaymentMethod] = "Credit Card")
)
```

> **Read this measure carefully — it is the one an examiner may probe.**
> It deliberately filters to **credit card trips only**, because cash tips are handed to the driver and never recorded, so every cash trip stores a tip of $0.
> Written the naive way — `DIVIDE(SUM(Tip), SUM(Fare))` across all trips — it returns **15.3%**, because 1,763 false zeros drag the average down. Filtering to card gives the true **20.3%**.
> This is the same data-quality finding from the report, expressed in DAX. If asked *"why is that measure filtered?"* you have an excellent answer ready.

Format `Total Revenue` and `Average Fare` as Currency, and `Tip Pct of Fare` as Percentage (**Measure tools → Format**).

## Step 5 — Build the visuals

Go to **Report view**. Add each visual from the Visualizations pane and drag the fields in.

### The four KPI cards (across the top)
| Visual | Field |
|---|---|
| **Card** | `Total Trips` → should read **6,220** |
| **Card** | `Total Revenue` → should read **$113,846.57** |
| **Card** | `Average Fare` → should read **$12.89** |
| **Card** | `Tip Pct of Fare` → should read **20.3%** (card trips only) |

> **Check these four numbers now.** If they match, your model is correct and everything below will be right.

### Demand by hour
- **Stacked column chart**
- X-axis: `HourLabel` · Y-axis: `Total Trips`
- Format → Title: *"When do people travel?"*

### Payment mix
- **Donut chart**
- Legend: `PaymentMethod` · Values: `Total Trips`
- Title: *"Payment mix"*

### Revenue by borough
- **Clustered bar chart**
- Y-axis: `PickupBorough` · X-axis: `Total Revenue`
- Title: *"Where does revenue come from?"*

### Revenue by distance band
- **Stacked column chart**
- X-axis: `DistanceBand` · Y-axis: `Total Revenue`
- Title: *"Long trips punch above their weight"*

### Slicers (down the left)
Add three **Slicer** visuals: `PaymentMethod`, `PickupBorough`, `DistanceBand`.

## Step 6 — Save
**File → Save as** → `Taxi_Analysis.pbix`

---

# Checking your work

Before the viva, confirm these against your report:

| Card | Must read |
|---|---|
| Total Trips | 6,220 |
| Total Revenue | $113,846.57 |
| Average Fare | $12.89 |

If all three match, your Power BI model agrees with your Excel workbook and your SQL queries — **three independent tools, same answer.** That is a genuinely strong thing to say in a viva.

---

# Demonstrating it to the examiner

1. **Open the `.pbix` before they arrive.** Never load a file live.
2. **Start with the cards** — "6,220 trips, $113,846 in revenue."
3. **Then show interactivity — this is the whole point of Power BI.** Click *Manhattan* on the borough chart and watch every other visual filter to it. Click it again to clear.
4. **Use a slicer** — select *Cash* and point out that the tip measure drops to zero, then explain why (cash tips never reach the meter).
5. **Land on the insight**, not the chart: *"Demand peaks at 6 p.m., so that is where the drivers should be."*

## If you cannot install Power BI in time

Say so plainly: *"I built the dashboard design and the measures — here is the layout and the DAX."* Then show the HTML version (`dashboard/taxi_dashboard.html`) in a browser and the figures in your report.

**Do not claim a live Power BI file you cannot open.** An examiner will forgive a tool you could not install. They will not forgive a claim that falls apart when they ask you to demonstrate it.

---

## Publishing to get a shareable link (optional)

If you want a link you can send:

1. In Power BI Desktop → **Home → Publish** → sign in with your **college Microsoft account** (a personal Outlook/Gmail account will not work — Power BI Service requires a work or school account).
2. Choose *My workspace* → Publish.
3. Open the link it gives you → **File → Embed report → Publish to web** for a public link, if your college tenant allows it.

Many college tenants disable *Publish to web*. If yours does, sharing the `.pbix` file itself is the reliable option.
