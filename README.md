# 🏳️‍🌈 LGB+ Health Disparities Analysis
**Data Source:** CDC Behavioral Risk Factor Surveillance System (BRFSS) 2024  
**Tools:** Python, Pandas, Seaborn, Plotly Dash

---

## Overview

This project analyzes health outcome disparities between LGB+ and straight respondents using the 2024 CDC BRFSS survey — one of the largest health surveys in the United States with over 400,000 respondents.

The analysis focuses on four key health outcomes:
- **Mental health** — Poor mental health days in the past 30 days. BRFSS Question: "Now thinking about your mental health, which includes stress, depression, and problems with emotions, for how many days during the past 30 days was your mental health not good?"
- **Cost barrier to care** — Whether respondents avoided care due to cost. BRFSS Question: "Was there a time in the past 12 months when you needed to see a doctor but could not because you could not afford it?"
- **Access to a personal doctor** — Whether respondents have a regular healthcare provider. "Do you have one person or a group of doctors that you think of as your personal health care provider?"
- **HIV testing rates** — Whether respondents have ever been tested for HIV. "Including fluid testing from your mouth, but not including tests you may have had for blood donation, have you ever been tested for H.I.V?"
- **General Health** -- General health of respondents, on a scale from "Excellent" to "Poor."

---

## Key Findings

| Metric | Bisexual | Other | Gay/Lesbian | Straight |
|---|---|---|---|---|
| Mean poor mental health days | 9.88 | 8.56 | 6.74 | 4.05 |
| Couldn't afford care (%) | 20.1% | 20.3% | 13.3% | 8.6% |
| No personal doctor (%) | 17.9% | 20.5% | 13.1% | 11.8% |
| Ever tested for HIV (%) | 52.8% | 40.9% | 64.4% | 34.0% |
| Poor General Health (%) | 5.2% | 8.5% | 4.4% | 4.6% | 

- **Analyses are no longer possible for transgender respondents as the BRFSS has removed questions pertaining to gender identity in the 2024 survey year**
- **Bisexual respondents report the most poor mental health days** of any orientation group (9.88) -- roughly 2.4x that of straight respondents (4.05). This aligns with the well-documented "bisexual health disparity" in public health literature.
- **LGB+ respondents face greater financial barriers to healthcare** and are less likely to have a regular personal doctor.
- **Gay/Lesbian respondents have the highest HIV testing rates**, reflecting greater awareness and access to sexual health services in this community.
- **Respondents who identified their sexual orientation as "Something Else" have the worst general health** 
- All group differences are statistically significant (chi-square p < 0.05). Given the large sample size (n=~245k), effect sizes are emphasized alongside p-values.

> **Note:** The BRFSS discontinued the `TRNSGNDR` variable in this survey year in accordance with executive orders from the Trump Administration. The website displays this message: "Any information on this page promoting gender ideology is extremely inaccurate and disconnected from truth. The Trump Administration rejects gender ideology due to the harms and divisiveness it causes." Sexual orientation analysis is restricted to respondents who answered `SOMALE` or `SOFEMALE` (n ≈ 245k). Respondents who did not answer these questions are excluded from orientation-based comparisons to avoid misclassification.

---

## Project Structure

```
lgb-health-disparities/
├── data/
│   └── LLCP2024.ASC    # Cleaned dataset
│   ├── LLCP2024.csv
├── notebooks/
│   ├── 01_data_cleaning.ipynb     # Parsing and cleaning the BRFSS ASCII file
│   ├── 02_eda.ipynb               # Group comparisons and statistical tests
│   └── 03_visualization.ipynb    # Static charts (matplotlib + seaborn)
├── visuals/
│   ├── chart1_mental_health_orientation.png
│   ├── chart2_med_cost.png
│   ├── chart3_pers_doc.png
│   ├── chart4_hiv_test.png
│   └── chart5_gen_health.png
├── app.py                         # Interactive Plotly Dash dashboard
├── requirements.txt
└── README.md
```

---

## Getting Started

### 1. Download the raw data

The raw data can be found on the CDC website: https://www.cdc.gov/brfss/annual_data/annual_data.html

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

Then open the link in your broswer.

---

## Dashboard

The interactive Plotly Dash dashboard allows you to explore all five metrics via a dropdown selector, with hover tooltips and summary stat cards for each group.

![Dashboard Preview](visuals/dashboard_preview.png)

---

## Requirements

```
numpy==1.21.0
pandas==1.2.5
plotly==6.7.0
dash==4.1.0
matplotlib
seaborn
scipy
```

Generate `requirements.txt` by running:

```bash
pip freeze > requirements.txt
```

---

## Data Notes

- **Missing data:** Responses coded as "Don't know" (7/77) or "Refused" (9/99) are recoded as `NaN` and excluded from calculations.
- **Sample sizes:** LGB+ respondents make up approximately 4–6% of the total sample, consistent with population estimates. All group comparisons use percentages rather than raw counts.

---

## Methodology

| Step | Description |
|---|---|
| Parsing | Fixed-width ASCII file parsed using `pd.read_fwf()` with column positions from the BRFSS codebook |
| Cleaning | Missing/refused values recoded to `NaN`; orientation labels harmonized from `SOMALE`/`SOFEMALE` |
| Analysis | Group means, proportions, and chi-square tests (`scipy.stats.chi2_contingency`) |
| Visualization | Static charts with `matplotlib`/`seaborn`; interactive dashboard with `Plotly Dash` |

*This project was completed as a portfolio piece exploring data analysis and visualization techniques using publicly available health survey data.*# lgb-health-disparities
