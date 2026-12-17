import sqlite3
import pandas as pd

df = pd.read_csv("data/speedtests.csv")

conn = sqlite3.connect("network_performance.db")

df.to_sql("speedtests", conn, if_exists="replace", index=False)
thresholds = pd.DataFrame({
    "technology": ["4G", "5G"],
    "threshold_mbps": [20, 100]
})

thresholds.to_sql("thresholds", conn, if_exists="replace", index=False)
query = """
WITH classified AS (
    SELECT
        s.*,
        CASE
            WHEN s.download_mbps < t.threshold_mbps THEN 1
            ELSE 0
        END AS is_bad
    FROM speedtests AS s
    INNER JOIN thresholds AS t
        ON s.technology = t.technology
)

SELECT
    city,
    operator,
    technology,
    COUNT(*) AS Samples,
    SUM(is_bad) AS Bad_Tests,
    ROUND(AVG(is_bad) * 100, 2) AS Bad_Test_Pct,
    ROUND(AVG(download_mbps), 2) AS Mean_DL_Mbps,
    MIN(download_mbps) AS Min_DL_Mbps,
    MAX(download_mbps) AS Max_DL_Mbps
FROM classified
GROUP BY city, operator, technology
ORDER BY city, operator, technology;
"""

result = pd.read_sql_query(query, conn)

print(result)

result.to_csv("sql_kpi_summary.csv", index=False)

conn.close()