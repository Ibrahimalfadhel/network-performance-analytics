import pandas as pd

python_results = pd.read_csv("kpi_summary.csv")
sql_results = pd.read_csv("sql_kpi_summary.csv")

keys = ["city", "operator", "technology"]

columns = keys + [
    "Samples", "Mean_DL_Mbps",
    "Bad_Tests", "Bad_Test_Pct"
]

python_results = python_results[columns].sort_values(keys).reset_index(drop=True)
sql_results = sql_results[columns].sort_values(keys).reset_index(drop=True)

pd.testing.assert_frame_equal(
    python_results,
    sql_results,
    check_dtype=False
)

print("Validation passed: Python and SQL results match.")