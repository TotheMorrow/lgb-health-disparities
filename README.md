# 🏳️‍🌈 LGBTQ+ Health Disparities Analysis
**Data Source:** CDC Behavioral Risk Factor Surveillance System (BRFSS) 2024  
**Tools:** Python, Pandas, Seaborn, Plotly Dash

---

## Overview

This project analyzes health outcome disparities between LGB+ and straight respondents using the 2024 CDC BRFSS survey — one of the largest health surveys in the United States with over 400,000 respondents.

The analysis focuses on four key health outcomes:
- **Mental health** — Poor mental health days in the past 30 days
- **Cost barrier to care** — Whether respondents avoided care due to cost
- **Access to a personal doctor** — Whether respondents have a regular healthcare provider
- **HIV testing rates** — Whether respondents have ever been tested for HIV

---

## Key Findings

| Metric | Bisexual | Gay/Lesbian | Straight |
|---|---|---|---|
| Mean poor mental health days | ~9.9 | ~6.7 | ~4.1 |
| Couldn't afford care (%) | Higher | Higher | Baseline |
| No personal doctor (%) | Higher | Higher | Baseline |
| Ever tested for HIV (%) | Higher | Highest | Lowest |

- **Bisexual respondents report the most poor mental health days** of any orientation group — roughly 2.4x more than straight respondents. This aligns with the well-documented "bisexual health disparity" in public health literature.
- **LGB+ respondents face greater financial barriers to healthcare** and are less likely to have a regular personal doctor.
- **Gay/Lesbian respondents have the highest HIV testing rates**, reflecting both greater awareness and access to sexual health services in this community.
- All group differences are statistically significant (chi-square p < 0.05). Given the large sample size (~400k respondents), effect sizes are emphasized alongside p-values.

> **Note:** Transgender identity analysis was not possible with the 2024 dataset, as the BRFSS discontinued the `TRNSGNDR` variable in this survey year. Sexual orientation analysis is restricted to respondents who answered `SOMALE` or `SOFEMALE` (n ≈ 245k). Respondents who did not answer these questions are excluded from orientation-based comparisons to avoid misclassification.

---

## Project Structure

```
lgbtq-health-disparities/
├── data/
│   └── brfss_2024_cleaned.csv     # Cleaned dataset (see note below)
├── notebooks/
│   ├── 01_data_cleaning.ipynb     # Parsing and cleaning the BRFSS ASCII file
│   ├── 02_eda.ipynb               # Group comparisons and statistical tests
│   └── 03_visualization.ipynb    # Static charts (matplotlib + seaborn)
├── visuals/
│   ├── chart1_mental_health_orientation.png
│   ├── chart2_cost_barrier.png
│   ├── chart3_no_personal_doctor.png
│   ├── chart4_hiv_testing.png
│   └── chart5_general_health.png
├── app.py                         # Interactive Plotly Dash dashboard
├── requirements.txt
└── README.md
```

---

## Getting Started

### 1. Download the raw data

The raw BRFSS ASCII file is not included in this repository due to its size (~1GB).

Download it directly from the CDC:
1. Go to https://www.cdc.gov/brfss/annual_data/annual_data.htm
2. Select **2024**
3. Download the **ASCII** version of the data and the **Codebook**
4. Place the `.ASC` file in the `data/` folder

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the notebooks in order

Open each notebook in VS Code or JupyterLab and run all cells:

```
01_data_cleaning.ipynb   →   02_eda.ipynb   →   03_visualization.ipynb
```

### 4. Launch the dashboard

```bash
python app.py
```

Then open http://127.0.0.1:8050 in your browser.

---

## Dashboard

The interactive Plotly Dash dashboard allows you to explore all five metrics via a dropdown selector, with hover tooltips and summary stat cards for each group.

![Dashboard Preview](visuals/chart1_mental_health_orientation.png)

---

## Requirements

```
pandas
numpy
matplotlib
seaborn
scipy
plotly
dash
```

Generate `requirements.txt` by running:

```bash
pip freeze > requirements.txt
```

---

## Data Notes

- **Survey design:** BRFSS is a complex stratified survey. This analysis uses unweighted counts for exploratory purposes. For publication-quality results, survey weights (`_LLCPWT`) should be applied using a library such as `statsmodels`.
- **Sample sizes:** LGB+ respondents make up approximately 4–6% of the total sample, consistent with population estimates. All group comparisons use percentages rather than raw counts to account for this imbalance.
- **Missing data:** Responses coded as "Don't know" (7/77) or "Refused" (9/99) are recoded as `NaN` and excluded from calculations.

---

## Methodology

| Step | Description |
|---|---|
| Parsing | Fixed-width ASCII file parsed using `pd.read_fwf()` with column positions from the BRFSS codebook |
| Cleaning | Missing/refused values recoded to `NaN`; orientation labels harmonized from `SOMALE`/`SOFEMALE` |
| Analysis | Group means, proportions, and chi-square tests (`scipy.stats.chi2_contingency`) |
| Visualization | Static charts with `matplotlib`/`seaborn`; interactive dashboard with `Plotly Dash` |

---

## References

- CDC BRFSS 2024 Annual Survey Data: https://www.cdc.gov/brfss/annual_data/annual_data.htm
- Mays, V.M. & Cochran, S.D. (2001). Mental health correlates of perceived discrimination among lesbian, gay, and bisexual adults. *American Journal of Public Health.*
- Gonzales, G. & Henning-Smith, C. (2017). Disparities in health and disability among older adults in same-sex cohabiting relationships. *Journal of Aging and Health.*

---

*This project was completed as a portfolio piece exploring data analysis and visualization techniques using publicly available health survey data.*
