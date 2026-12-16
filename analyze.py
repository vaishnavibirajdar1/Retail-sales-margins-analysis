import pandas as pd

path = "retail-sales-raw-3.csv"
df = pd.read_csv(path)
print("Raw rows:", len(df))

# 1. Category नावे सरळ करणे
df["category"] = df["category"].str.strip().str.title()

# 2. Duplicates काढणे
dup = df.duplicated().sum()
df = df.drop_duplicates()

# 3. Missing unit_price असलेल्या rows वगळणे
missing = df["unit_price"].isna().sum()
df = df.dropna(subset=["unit_price"])

print("Duplicates removed:", dup)
print("Missing price rows removed:", missing)
print("Clean rows:", len(df))

# 4. तारीख तपासणे आणि महिना काढणे
df["date"] = pd.to_datetime(df["date"], errors="coerce")
bad_dates = df["date"].isna().sum()
df = df.dropna(subset=["date"])
df["month"] = df["date"].dt.to_period("M").astype(str)
print("Invalid dates removed:", bad_dates)

# 5. Returned rows वेगळ्या करणे
returned_rows = (df["returned"] == 1).sum()
sales = df[df["returned"] == 0].copy()
print("Returned rows excluded:", returned_rows)
print("Rows used for sales:", len(sales))

# 6. Net sales, cost आणि gross profit
sales["net_sales"] = sales["quantity"] * sales["unit_price"]
sales["cost"] = sales["quantity"] * sales["unit_cost"]

summary = sales.groupby(["month", "category"])[["net_sales", "cost"]].sum().reset_index()
summary["gross_profit"] = summary["net_sales"] - summary["cost"]
summary["gross_margin_pct"] = (summary["gross_profit"] / summary["net_sales"] * 100).round(2)
summary = summary.round(2)

print(summary.to_string())
print("Total net sales:", round(sales["net_sales"].sum(), 2))
print("Summary total :", round(summary["net_sales"].sum(), 2))

df.to_csv("clean-sales.csv", index=False)
summary.to_csv("summary-month-category.csv", index=False)
print("Saved clean-sales.csv and summary-month-category.csv")
# ---------- VALIDATION ----------
print("\n--- VALIDATION ---")
results = []

# Test 1: Net sales चा हाताने हिशोब (एक महिना + एक category)
t = sales[(sales["month"] == "2026-01") & (sales["category"] == "Office")]
expected = float((t["quantity"] * t["unit_price"]).sum())
observed = float(summary[(summary["month"] == "2026-01") & (summary["category"] == "Office")]["net_sales"].iloc[0])
results.append(("Net sales Jan Office", expected, observed))

# Test 2: Gross profit = net sales - cost (सगळ्यासाठी)
expected = round(float(sales["net_sales"].sum() - sales["cost"].sum()), 2)
observed = round(float(summary["gross_profit"].sum()), 2)
results.append(("Total gross profit", expected, observed))

# Test 3: Row count जुळणे (clean rows = sales rows + returned rows)
expected = len(df)
observed = len(sales) + int(returned_rows)
results.append(("Row count reconcile", expected, observed))

for name, exp, obs in results:
    status = "PASS" if abs(exp - obs) < 0.01 else "FAIL"
    print(f"{name} | expected={exp} | observed={obs} | {status}")

pd.DataFrame(results, columns=["test", "expected", "observed"]).to_csv("validation-results.csv", index=False)
print("Saved validation-results.csv")
# ---------- EXCEL WORKBOOK ----------
validation_df = pd.DataFrame(results, columns=["test", "expected", "observed"])
validation_df["result"] = ["PASS" if abs(e - o) < 0.01 else "FAIL" for e, o in zip(validation_df["expected"], validation_df["observed"])]

notes = pd.DataFrame({
    "item": [
        "Input", "Source", "Duplicates removed", "Missing unit_price removed",
        "Invalid dates removed", "Clean rows", "Returned rows excluded", "Rows used for sales",
        "Net sales", "Gross profit", "Gross margin %", "Note",
    ],
    "detail": [
        "retail-sales-raw-3.csv (synthetic practice data)",
        "SWYNEX Task 2 supplied file",
        int(dup), int(missing), int(bad_dates), len(df), int(returned_rows), len(sales),
        "sum(quantity x unit_price) for valid non-returned rows",
        "net sales - sum(quantity x unit_cost) for the same rows",
        "gross profit / net sales",
        "All data is fictional; used for practice only",
    ],
})

with pd.ExcelWriter("analysis-workbook.xlsx") as writer:
    summary.to_excel(writer, sheet_name="Summary", index=False)
    validation_df.to_excel(writer, sheet_name="Validation", index=False)
    notes.to_excel(writer, sheet_name="Assumptions", index=False)
    df.to_excel(writer, sheet_name="Clean_Data", index=False)

print("Saved analysis-workbook.xlsx")