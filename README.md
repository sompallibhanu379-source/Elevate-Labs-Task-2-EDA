# Task 2 · Exploring Titanic passenger records

This analysis uses all 891 rows from the [Seaborn Titanic CSV](https://github.com/mwaskom/seaborn-data/blob/master/titanic.csv). Keeping high fares preserves the original class mix. The age summary covers 714 known ages. Each correlation uses rows where both values are present.

## Findings

- The mean fare (32.20) is more than twice the median (14.45). A long right tail pulls the average up. The boxplot flags unusual fares for review.
- Survival was 136/216 (63.0%) in first class, 87/184 (47.3%) in second and 119/491 (24.2%) in third. The negative correlation between class number and survival (−0.34) reflects how classes are numbered.
- Within third class, 72 of 144 female passengers survived (50.0%), compared with 47 of 347 male passengers (13.5%). These differences describe the sample and do not prove cause.
- Age has a weak linear correlation with survival (−0.08). Missing ages and nonlinear patterns limit this comparison.

Open survival.html locally to hover over each group for counts. See survival.csv and statistics.csv for the underlying numbers. Class and survival are discrete codes, so interpret them using counts and rates.

![Numeric distributions](histograms.png)
![Boxplots of numeric fields](boxplots.png)
![Correlation matrix](correlations.png)

## Run in Cursor on macOS

Open the extracted folder containing requirements.txt. Choose Terminal → New Terminal. Run each line in order with Python 3.11 or 3.12.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python explore.py
```

The outputs are included. Running the script regenerates them. See [Interview.md](Interview.md) for eight practice questions.
