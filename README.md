# Manchester United — The Premier League Trophy Drought Analysis

A full end-to-end data analytics project examining why Manchester United 
have not won the Premier League since Sir Alex Ferguson retired in 2013, 
and modelling when they might realistically challenge again.

## 📊 Live Dashboard
[View the Tableau Dashboard](https://public.tableau.com/app/profile/samrawit.anteneh/viz/ManchesterUnitedTrophyDroughtAnalysis/ManUtdAnalysisDashboard)

## 🔍 Project Overview
This project covers four phases of analysis:

- **Performance Decline** — season by season points, positions and champions gap
- **Manager Analysis** — points per game comparison across all post-Fergie managers
- **Transfer Analysis** — does spending more money lead to better finishes?
- **Silverware Forecast** — Monte Carlo simulation of 10,000 possible futures

## 📁 Project Structure
manutd_analysis/
├── data/processed/     ← clean CSVs used for analysis
├── notebooks/          ← one Jupyter notebook per day/phase
├── outputs/figures/    ← saved chart PNGs
├── src/
│   └── config.py       ← central configuration
└── requirements.txt

## 🛠️ Tools & Technologies
- **Python** — pandas, matplotlib, scikit-learn, numpy
- **Tableau Public** — interactive dashboard
- **Jupyter Notebooks** — analysis and visualisation
- **football-data.org** — match data API

## 📈 Key Findings
- Average points dropped from **85** (Fergie era) to **66** (post-Fergie)
- Champions gap grew from **1 point** behind to **35 points** behind
- No post-Fergie manager has hit the **2.0 PPG** title challenger threshold
- Transfer spend shows **no consistent correlation** with league finish
- Monte Carlo model gives United a **24% chance** of winning the PL in the next 10 years
- Most likely title window if it happens: **2027/28**

## 🚀 How to Run
```bash
# Clone the repo
git clone https://github.com/Samrawitg/manchester-united-trophy-drought.git

# Create virtual environment
python3.11 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Open notebooks in VS Code and run in order
# day1 → day2 → day3 → day4 → day5 → day6 → day7
```

## 📬 Contact
[Samrawit Anteneh | LinkedIn](https://www.linkedin.com/in/samrawit-anteneh)