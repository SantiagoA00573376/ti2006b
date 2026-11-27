# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# MAGIC %md
# MAGIC # Basic statistics: transaction amounts by channel
# MAGIC
# MAGIC **Author:** Santiago (A00573376) · TI2006B · Activity 4.2 – MLOps in Databricks
# MAGIC
# MAGIC | Item | Value |
# MAGIC |---|---|
# MAGIC | **Question** | How do transaction amounts vary across channels? |
# MAGIC | **Data source** | Synthetic data generated in this notebook with NumPy (`default_rng(42)`). No private or sensitive data is used. |
# MAGIC | **Rows** | 200 (100 `Online`, 100 `Store`) |
# MAGIC | **Numeric column** | `amount` – transaction amount in *synthetic units* (lognormal, μ = 3.5, σ = 0.6, rounded to 2 decimals) |
# MAGIC | **Category** | `channel` – `Online` or `Store` |
# MAGIC | **Missing-value policy** | One amount is set to `NaN` on purpose. Rows with a missing `amount` or `channel` are **excluded** (listwise deletion) before statistics and charts, so both use exactly the same cleaned rows. |
# MAGIC | **Filtering / sampling** | None besides removing missing values. |
# MAGIC
# MAGIC Both channels are drawn from the **same** distribution, so any difference between them is random noise, not a real channel effect.
# MAGIC
# MAGIC > **Edited on GitHub:** this note was added in the GitHub web editor and pulled back into the Databricks Git folder.

# COMMAND ----------

# MAGIC %md
# MAGIC ## 0. Setup
# MAGIC Plotly is not preinstalled on serverless compute, so it is installed as a notebook-scoped library. The Job uses this same cell, so it gets the same dependency.

# COMMAND ----------

# MAGIC %pip install -q plotly

# COMMAND ----------

dbutils.library.restartPython()

# COMMAND ----------

# MAGIC %md
# MAGIC ## 1. Load libraries and build the data

# COMMAND ----------

import numpy as np
import pandas as pd
import plotly
import plotly.express as px

rng = np.random.default_rng(42)
df = pd.DataFrame({
    "channel": ["Online"] * 100 + ["Store"] * 100,
    "amount": np.round(rng.lognormal(3.5, 0.6, 200), 2),
})
df.loc[0, "amount"] = np.nan

print("Versions (numpy, pandas, plotly):", np.__version__, pd.__version__, plotly.__version__)

# COMMAND ----------

# MAGIC %md
# MAGIC ## 2. Missing values and cleaning

# COMMAND ----------

print("Rows:", len(df))
print("Missing values:\n", df[["amount", "channel"]].isna().sum())

clean = df.dropna(subset=["amount", "channel"]).copy()
if len(clean) < 2 or not np.isfinite(clean["amount"]).all():
    raise ValueError("Need at least two finite amounts")

print("Analyzed rows:", len(clean), "| Excluded rows:", len(df) - len(clean))

# COMMAND ----------

# MAGIC %md
# MAGIC ## 3. Descriptive statistics
# MAGIC `describe()` reports count, mean, **sample** standard deviation (ddof = 1), min, quartiles and max.

# COMMAND ----------

print(clean["amount"].describe().round(2))
print("Median:", round(clean["amount"].median(), 2))

by_channel = clean.groupby("channel")["amount"].agg(
    ["count", "mean", "median", "std", "min", "max"]
).round(2)
print(by_channel)

# Count reconciliation: grouped counts must add up to the analyzed rows
assert by_channel["count"].sum() == len(clean), "Grouped counts do not match analyzed rows"
print("Check OK: grouped counts sum to", by_channel["count"].sum())

# COMMAND ----------

# MAGIC %md
# MAGIC ## 4. Interactive Plotly charts

# COMMAND ----------

histogram = px.histogram(
    clean, x="amount", nbins=20, title="Transaction amount distribution",
    labels={"amount": "Amount (synthetic units)"},
)
histogram.show()

# COMMAND ----------

box = px.box(
    clean, x="channel", y="amount", title="Amounts by channel",
    labels={"amount": "Amount (synthetic units)", "channel": "Channel"},
)
box.show()

# COMMAND ----------

# MAGIC %md
# MAGIC ## 5. Interpretation and conclusions
# MAGIC
# MAGIC * **From the statistics:** of 200 rows, 1 amount was missing, so 199 rows were analyzed (Online 99 + Store 100 = 199). Overall: mean = 37.61, median = 32.06, sample std = 23.12, min = 9.21, Q1 = 22.31, Q3 = 45.72, max = 190.25. The **mean is higher than the median**, which indicates a right-skewed distribution: a few large transactions pull the mean up.
# MAGIC * **From the histogram:** most amounts are concentrated between about 10 and 50 units (75 % are ≤ 45.72), with a long tail to the right that reaches 190. The skew agrees with mean > median, so the **median is the better "typical" amount**.
# MAGIC * **From the box plot:** both channels have similar medians (Online 32.78, Store 30.64) and overlapping boxes (IQRs). Store has a higher mean (39.55 vs 35.65) and a larger spread (std 27.84 vs 17.01) mainly because of a few high outliers, including the maximum of 190.25. Because both channels come from the same distribution, these differences are random noise, not a channel effect.
# MAGIC * **Group sizes:** groups are slightly uneven (Online 99, Store 100) because the excluded row belonged to Online.
# MAGIC * **Effect of excluding rows:** only 1 of 200 rows (0.5 %) was dropped, so the impact on the results is negligible. With many missing values, or if values were missing for a reason (e.g. only large transactions), dropping them could bias the statistics.
# MAGIC * **Limitation:** the data are synthetic and small (≈ 100 per group), so the results describe this sample only. No hypothesis test was run, and the findings cannot be generalized to real channels.
# MAGIC
# MAGIC **Reproducibility:** NumPy seed `42`, `lognormal(3.5, 0.6, 200)`, the same missing-value rule and the same package versions printed above.
