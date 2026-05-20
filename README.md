# Customer Analytics & Funnel Optimization Dashboard

A data analytics portfolio project simulating a telecom digital channels funnel — built to demonstrate business analyst skills in customer behaviour analysis, funnel optimisation, and self-service improvement.

**Live demo →** [abhilashchinnamsetti.github.io/telecom-funnel-dashboard](https://abhilashchinnamsetti.github.io/telecom-funnel-dashboard)

---

## What it covers

| Area | Detail |
|---|---|
| Funnel analysis | 5-stage purchase funnel across web & PWA (app) channels |
| Conversion tracking | Daily conversion rates with 90-day trend simulation |
| Self-service vs support | Breakdown by journey type — new sub, upgrade, SIM swap, cancellation |
| Drop-off analysis | Checkout abandonment reasons with estimated recovery impact |
| KPI dashboard | Visitors, conversion rate, self-service rate, support contact volume |

---

## Business context

This project mirrors the analytics work done in digital channels teams at telecom companies — tracking how users move through subscription purchase flows, where they drop off, and what drives self-service adoption vs support escalation.

Key questions it answers:
- Where in the funnel are users dropping off, and by how much?
- Do web and app (PWA) users behave differently?
- Which journey types still rely heavily on support?
- What are the highest-impact areas to A/B test for conversion uplift?

---

## Tech stack

- **Python** — data generation (`pandas`, `numpy`)
- **HTML / CSS / JavaScript** — dashboard frontend
- **Chart.js** — interactive charts
- **GitHub Pages** — deployment

---

## Project structure

```
telecom-funnel-dashboard/
├── index.html              # Dashboard frontend
├── data/
│   ├── funnel_data.py      # Generates all CSV + JSON data files
│   ├── funnel_daily.csv    # 90-day daily funnel data (web + app)
│   ├── self_service.csv    # Self-service rates by journey type
│   ├── abandonment_reasons.csv
│   └── kpi_summary.json    # Aggregated KPIs (last 30 days)
└── README.md
```

---

## Run locally

**1. Generate the data**

```bash
pip install pandas numpy
python data/funnel_data.py
```

**2. Serve the dashboard**

```bash
# Python 3
python -m http.server 8000
```

Then open [http://localhost:8000](http://localhost:8000) in your browser.

> The dashboard also works by opening `index.html` directly — KPIs fall back to static values if the JSON file isn't served.

---

## Key insights from the data

- **App users convert at 2.1× the rate** of web users past plan-selection — PWA improvements have the highest ROI for conversion uplift
- **Cancellation journeys have the lowest self-service rate (31%)** — a high-value area for improved digital retention flows
- **Price perception (34%) and too many steps (22%)** are the top checkout abandonment drivers — addressing these could recover ~1,200 conversions/month
- **Week 5 spike in web conversions** aligns with simulated promotional period — demonstrates value of campaign-aware funnel tracking

---

## Skills demonstrated

- Customer funnel analysis & drop-off quantification
- Channel comparison (web vs app / PWA)
- Self-service optimisation thinking
- Data-driven requirement identification
- End-to-end: data generation → analysis → visualisation → insight

---

*Built as a portfolio project to demonstrate business analyst skills for digital channels roles in telecom.*