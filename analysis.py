"""
Recruitment Analytics Dashboard
Run with: python analysis.py
The included dataset is synthetic and intended for coursework.
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent
df = pd.read_csv(BASE / "recruitment_dataset.csv")
df["Application_Date"] = pd.to_datetime(df["Application_Date"])
out = BASE / "charts"
out.mkdir(exist_ok=True)

total = len(df)
hires = (df["Final_Status"] == "Hired").sum()
print("RECRUITMENT ANALYTICS SUMMARY")
print("-----------------------------")
print(f"Total candidates: {total}")
print(f"Successful hires: {hires}")
print(f"Hire rate: {hires / total:.1%}")
print("\nApplications by source:")
print(df["Source"].value_counts())
print("\nFinal outcomes:")
print(df["Final_Status"].value_counts())

df["Source"].value_counts().plot(kind="bar", title="Applications by Recruitment Source")
plt.xlabel("Source"); plt.ylabel("Candidates"); plt.tight_layout()
plt.savefig(out / "applications_by_source.png", dpi=160); plt.close()

order = ["Hired", "Offer Declined", "Not Offered", "Rejected at Client Interview", "Rejected at HR Interview", "Rejected at Screening"]
df["Final_Status"].value_counts().reindex(order, fill_value=0).plot(kind="bar", title="Candidate Outcomes")
plt.xlabel("Final Status"); plt.ylabel("Candidates"); plt.xticks(rotation=25, ha="right"); plt.tight_layout()
plt.savefig(out / "candidate_outcomes.png", dpi=160); plt.close()

(df[df["Final_Status"] == "Hired"]["Position"].value_counts()
 .plot(kind="bar", title="Successful Hires by Position"))
plt.xlabel("Position"); plt.ylabel("Hires"); plt.tight_layout()
plt.savefig(out / "hires_by_position.png", dpi=160); plt.close()

monthly = df.assign(Month=df["Application_Date"].dt.to_period("M").astype(str)).groupby("Month").agg(
    Applications=("Candidate_ID", "count"),
    Hires=("Final_Status", lambda x: (x == "Hired").sum())
)
monthly.plot(marker="o", title="Monthly Applications and Hires")
plt.xlabel("Month"); plt.ylabel("Candidates"); plt.tight_layout()
plt.savefig(out / "monthly_trend.png", dpi=160); plt.close()
print("\nCharts saved in the charts folder.")
