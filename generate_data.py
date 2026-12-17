import pandas as pd
import numpy as np
from itertools import product

np.random.seed(42)

# Dataset configuration
operators = ["Operator A", "Operator B"]
cities = ["Riyadh", "Jeddah", "Dammam"]
technologies = ["4G", "5G"]

tests_per_group = 50

median_speeds = {"4G": 40, "5G": 250}
records = []
# Calculate total tests
total_tests = len(operators) * len(cities) * len(technologies) * tests_per_group

print("Total tests:", total_tests)

# Generate synthetic tests
for operator, city, technology, i in product(operators, cities, technologies, range(1, tests_per_group + 1)):
    download_speed = np.random.lognormal(mean=np.log(median_speeds[technology]), sigma=0.6)
    records.append({
    "operator": operator,
    "city": city,
    "technology": technology,
    "download_mbps": round(download_speed, 2)
})
#DataFrame 
df = pd.DataFrame(records)

#print(df.head())
#print(df.shape)

#Test ID
df["test_id"] = range(1, len(df) + 1)


print(df.head())
#Export Data
df.to_csv("data/speedtests.csv", index=False)