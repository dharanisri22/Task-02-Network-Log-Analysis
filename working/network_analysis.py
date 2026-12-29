import pandas as pd

# Load original network logs
df = pd.read_csv("input/practice-data.csv")

# Group alerts by asset
asset_summary = df.groupby("asset").agg(
    total_alerts=("event_id", "count"),
    high_severity=("severity", lambda x: (x == "high").sum()),
    allow_count=("decision", lambda x: (x == "allow").sum()),
    deny_count=("decision", lambda x: (x == "deny").sum()),
    review_count=("decision", lambda x: (x == "review").sum())
).reset_index()

# Identify high severity events allowed
high_allow = df[
    (df["severity"] == "high") &
    (df["decision"] == "allow")
].copy()

# Add review status
high_allow["analysis_status"] = "Needs Investigation"

# Save outputs
asset_summary.to_csv("output/asset-summary.csv", index=False)
high_allow.to_csv("output/high-severity-allow-review.csv", index=False)

print("Analysis completed successfully.")
print("\nAsset Summary:")
print(asset_summary)
print("\nHigh Severity Allow Records:")
print(high_allow.to_string(index=False))
