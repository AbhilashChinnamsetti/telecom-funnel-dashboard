import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json
import os

np.random.seed(42)

# ── Config ────────────────────────────────────────────────────────────────────
DAYS = 90
START_DATE = datetime(2024, 1, 1)
OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))

# ── 1. Daily funnel data (web + app) ─────────────────────────────────────────
dates = [START_DATE + timedelta(days=i) for i in range(DAYS)]

def make_funnel_series(base, noise=0.08, trend=0.003):
    vals = []
    for i in range(DAYS):
        val = base * (1 + trend * i) * (1 + np.random.uniform(-noise, noise))
        vals.append(int(val))
    return vals

web_landing    = make_funnel_series(3300)
web_plan_view  = [int(v * np.random.uniform(0.68, 0.74)) for v in web_landing]
web_plan_sel   = [int(v * np.random.uniform(0.50, 0.56)) for v in web_plan_view]
web_checkout   = [int(v * np.random.uniform(0.54, 0.60)) for v in web_plan_sel]
web_confirmed  = [int(v * np.random.uniform(0.52, 0.58)) for v in web_checkout]

app_landing    = make_funnel_series(1400, noise=0.06)
app_plan_view  = [int(v * np.random.uniform(0.76, 0.82)) for v in app_landing]
app_plan_sel   = [int(v * np.random.uniform(0.60, 0.66)) for v in app_plan_view]
app_checkout   = [int(v * np.random.uniform(0.68, 0.74)) for v in app_plan_sel]
app_confirmed  = [int(v * np.random.uniform(0.64, 0.70)) for v in app_checkout]

funnel_df = pd.DataFrame({
    "date":            [d.strftime("%Y-%m-%d") for d in dates],
    "web_landing":     web_landing,
    "web_plan_view":   web_plan_view,
    "web_plan_select": web_plan_sel,
    "web_checkout":    web_checkout,
    "web_confirmed":   web_confirmed,
    "app_landing":     app_landing,
    "app_plan_view":   app_plan_view,
    "app_plan_select": app_plan_sel,
    "app_checkout":    app_checkout,
    "app_confirmed":   app_confirmed,
})

funnel_df["web_conversion_rate"]  = (funnel_df["web_confirmed"]  / funnel_df["web_landing"]  * 100).round(2)
funnel_df["app_conversion_rate"]  = (funnel_df["app_confirmed"]  / funnel_df["app_landing"]  * 100).round(2)

funnel_df.to_csv(os.path.join(OUTPUT_DIR, "funnel_daily.csv"), index=False)
print(f"✓ funnel_daily.csv  ({len(funnel_df)} rows)")

# ── 2. Self-service vs support by journey type ────────────────────────────────
journey_types = ["New subscription", "Plan upgrade", "SIM swap", "Cancellation"]
self_service_rates = [0.72, 0.58, 0.65, 0.31]

ss_records = []
for jtype, ss_rate in zip(journey_types, self_service_rates):
    total = np.random.randint(8000, 15000)
    ss    = int(total * ss_rate)
    sup   = total - ss
    ss_records.append({
        "journey_type":        jtype,
        "total_sessions":      total,
        "self_service":        ss,
        "support_contacted":   sup,
        "self_service_rate_%": round(ss_rate * 100, 1),
    })

ss_df = pd.DataFrame(ss_records)
ss_df.to_csv(os.path.join(OUTPUT_DIR, "self_service.csv"), index=False)
print(f"✓ self_service.csv  ({len(ss_df)} rows)")

# ── 3. Checkout abandonment reasons ──────────────────────────────────────────
reasons = ["Price too high", "Too many steps", "Technical error",
           "Unsure about plan", "Payment issue"]
shares  = [34, 22, 18, 15, 11]

abandon_df = pd.DataFrame({
    "reason":           reasons,
    "share_%":          shares,
    "estimated_count":  [int(s / 100 * 4800) for s in shares],
})
abandon_df.to_csv(os.path.join(OUTPUT_DIR, "abandonment_reasons.csv"), index=False)
print(f"✓ abandonment_reasons.csv  ({len(abandon_df)} rows)")

# ── 4. KPI summary (last 30 days) ────────────────────────────────────────────
last30 = funnel_df.tail(30)
prev30 = funnel_df.iloc[-60:-30]

kpi = {
    "visitors_total":          int(last30["web_landing"].sum() + last30["app_landing"].sum()),
    "visitors_delta_%":        round((last30["web_landing"].sum() + last30["app_landing"].sum()) /
                                     (prev30["web_landing"].sum() + prev30["app_landing"].sum()) * 100 - 100, 1),
    "web_conversion_rate_avg": round(last30["web_conversion_rate"].mean(), 2),
    "app_conversion_rate_avg": round(last30["app_conversion_rate"].mean(), 2),
    "total_conversions":       int(last30["web_confirmed"].sum() + last30["app_confirmed"].sum()),
}

with open(os.path.join(OUTPUT_DIR, "kpi_summary.json"), "w") as f:
    json.dump(kpi, f, indent=2)
print(f"✓ kpi_summary.json")

# ── Summary ───────────────────────────────────────────────────────────────────
print("\n── KPI snapshot (last 30 days) ──────────────────────────")
for k, v in kpi.items():
    print(f"  {k}: {v}")
print("\nAll files written to:", OUTPUT_DIR)