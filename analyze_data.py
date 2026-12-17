import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/speedtests.csv")
thresholds = {"4G": 20, "5G": 100}
df["is_bad"] = df["download_mbps"] < df["technology"].map(thresholds)
#print("Total rows:", len(df))
#print("Total columns:", len(df.columns))
#print("Unique test IDs:", df["test_id"].nunique())
#print(df.isna().sum())#- isna() checks every cell and returns True if the value is missing. sum() counts the missing values in each column.
#print(df[df["download_mbps"] <= 20])
#print(df.groupby(["operator", "city", "technology"]).size())# - groupby() groups records by the selected columns. size() counts the number of rows in each group.
#print(df["download_mbps"].describe())#The describe() method provides a statistical summary of a numerical column.
#print(df.groupby("technology")["download_mbps"].describe())
#print(df.groupby(["operator","technology"])["download_mbps"].median().rename("Median DL Mbps").reset_index())
#pd.set_option("display.max_columns", None) to make out put saperted in diffreant lines
#print(df.groupby(["city","operator", "technology"])["download_mbps"].agg(Sample="count",Mean_DL_Mps="mean",Median_DL_Mps="median",Minimum_Speed="min",Maximum_Speed="max",Standard_deviation="std",P10=lambda x: x.quantile(0.10),P90=lambda x: x.quantile(0.90),Skewness="skew").round(2))
summary = df.groupby(["city","operator", "technology"])["download_mbps"].agg(Sample="count",Mean_DL_Mps="mean",Median_DL_Mps="median",Minimum_Speed="min",Maximum_Speed="max",Standard_deviation="std",P10=lambda x: x.quantile(0.10),P90=lambda x: x.quantile(0.90),Skewness="skew").round(2)
summary = summary.reset_index()
summary_4g = summary[summary["technology"] == "4G"]
#print(summary_4g.sort_values(by="P10").head(3))
worst_groups = summary.sort_values("P10").groupby("technology").head(3)
#print(worst_groups)
#print(summary.sort_values(by="P10", ascending=True))
#print(df.groupby(["city", "operator", "technology"])["is_bad"].mean() * 100)
#print(df.head(10))
summary = df.groupby(["city", "operator", "technology"]).agg( Samples=("download_mbps", lambda x: x.count()), Mean_DL_Mbps=("download_mbps", lambda x: x.mean()), Median_DL_Mbps=("download_mbps", lambda x: x.median()), Bad_Tests=("is_bad", lambda x: x.sum()),Bad_Test_Pct=("is_bad", lambda x: x.mean() * 100),P10=("download_mbps", lambda x: x.quantile(0.10))
).round(2)

#print(summary.sort_values(by="Bad_Test_Pct", ascending=False).groupby("technology").head(3))
worst_groups = summary.sort_values(
    by=["Bad_Test_Pct", "P10"],
    ascending=[False, True]
).groupby("technology").head(3)

print(worst_groups)
#worst_groups["Bad_Test_Pct"].plot(kind="barh")

plt.xlabel("Bad Tests (%)")
plt.title("Network Optimization Priorities")
plt.tight_layout()
#plt.show()
ax = worst_groups["Bad_Test_Pct"].plot(kind="barh")


colors = worst_groups.index.get_level_values("technology").map( {"4G": "steelblue", "5G": "orange"})#Color bars by technology
plt.xlabel("Bad Tests (%)")# naming x vector
plt.ylabel("")#	Removes the unnecessary vertical axis title
plt.title("Network Optimization Priorities")
plt.xlim(0, 22)#Sets the horizontal axis range, leaving room for labels
plt.tight_layout()
ax = worst_groups["Bad_Test_Pct"].plot(kind="barh", color=colors)
ax.invert_yaxis()#Places the highest priority at the top
ax.bar_label(ax.containers[0], fmt="%.1f%%", padding=3)#Displays the percentage beside each bar
plt.show()
plt.savefig("optimization_priorities.png", dpi=300, bbox_inches="tight")#Export the KPI summary
summary.reset_index().to_csv("kpi_summary.csv", index=False)