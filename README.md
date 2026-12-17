# Network Performance Analytics

## Project Overview

This project focuses on identifying low-performing mobile
network segments across different cities, operators, and
technologies using Python and SQL.

The analysis uses performance KPIs to identify and prioritize
areas that require further network optimization.

## Business Objective

Identifying low-performing network segments is the first
step toward developing an effective optimization plan.

This project aims to support data-driven decision-making,
prioritize network investigations, and ultimately improve
customer experience.

## Dataset

The dataset consists of 600 synthetic download speed tests
across two mobile operators, three cities (Riyadh, Jeddah,
and Dammam), and two technologies (4G and 5G).

Each city-operator-technology combination contains 50 tests,
allowing balanced performance comparisons.

Download speeds are generated using a lognormal distribution
with a fixed random seed to ensure reproducibility.

## Tools and Technologies


- Python
  - Pandas: Data manipulation and analysis
  - NumPy: Synthetic data generation
  - Matplotlib: Data visualization
  - sqlite3: Database connectivity
- SQL (SQLite): Querying and aggregating data
- Visual Studio Code: Development environment
- GitHub: Project publishing and version control

## Methodology

1. Generate a balanced synthetic network performance dataset.
2. Validate missing values, unique IDs, and sample sizes.
3. Calculate performance KPIs, including mean, median,
   P10, P90, and bad-test percentage.
4. Classify poor-performing tests using technology-specific thresholds.
5. Rank network segments by bad-test percentage and P10.
6. Visualize network optimization priorities.
7. Reproduce the analysis using SQL.
8. Validate shared KPI results between Python and SQL.

## Key Findings


- **4G:** Operator B in Jeddah recorded 18% bad tests and the lowest 4G P10 of 15.87 Mbps, making it the highest-priority 4G segment.
- **5G:** Operator B in Dammam recorded the highest 5G bad-test percentage at 6%, with a P10 of 138.72 Mbps.

These findings represent simulated performance differences rather than actual operator performance.

## Visualization

![Network Optimization Priorities](optimization_priorities.png)

## Recommendations

- Prioritize Operator B's 4G performance in Jeddah and 5G performance in Dammam for further investigation.
- Investigate potential coverage issues, interference, congestion, and resource utilization.
- Collect additional RF measurements to support root cause analysis.

## Limitations

- The dataset is synthetic and does not represent actual operator performance.
- Only download speed is analyzed.
- The performance thresholds are assumed rather than industry standards.
- The available data cannot establish the root cause of poor performance.

## How to Run
## How to Run

**1. Install the required libraries**

```bash
python -m pip install -r requirements.txt
```

**2. Generate the synthetic dataset**

```bash
python generate_data.py
```

**3. Run the Python analysis**

```bash
python analyze_data.py
```

**4. Run the SQL analysis**

```bash
python sql_analysis.py
```

**5. Validate the results**

```bash
python validate_results.py
```

Expected validation message:

```text
Validation passed: Python and SQL results match.
```