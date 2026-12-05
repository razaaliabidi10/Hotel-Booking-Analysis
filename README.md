# Task 01: Hotel Booking Demand: Data Analysis & Visualization

**Devixo Solutions | AI/ML Internship Program | Task 01**
**Author:** Raza Ali | **Domain:** AI/ML | **Date:** 07-DEC-2026

## Project Objective
live app: https://hotel-booking-analysis-easzss7h7ysxtqqfgv4tig.streamlit.app/
Run a complete data-analysis pipeline (loading, understanding, cleaning, EDA, statistics, visualization, insights) on real hotel booking data to find out **what drives booking cancellations and room rates**.

## Dataset
- **Name:** Hotel Booking Demand
- **Source:** Kaggle: https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand
- **Size:** 119,390 rows x 32 columns (87,219 rows x 35 columns after cleaning and feature engineering)
- **Content:** Booking records for a City Hotel and a Resort Hotel in Portugal (2015 to 2017): lead time, stay length, guests, market segment, deposit type, daily rate, cancellation status and more.

## Technologies & Libraries
Python 3, Jupyter Notebook / Google Colab, **Pandas**, **NumPy**, **Matplotlib**, **Seaborn**, **Streamlit** and **Plotly** (dashboard)

## Project Workflow
Dataset selection -> Loading -> Understanding -> Cleaning -> EDA -> Statistical analysis -> Visualization -> Insights -> Conclusion -> Documentation -> GitHub

## Data Cleaning Summary
| Problem found | Action | Reason |
|---|---|---|
| `company` 94.31% missing | Dropped column | Imputing would invent data for almost every row |
| `agent` 13.69% missing | Filled with 0 | Missing means no agent was involved |
| `country` 0.41% missing | Filled with "Unknown" | Mode would wrongly assign guests to Portugal |
| `children` 4 missing | Filled with 0 (median) | Tiny share, 0 is the median and mode |
| 32,001 duplicate rows (26.8%) | Removed | Duplicates double-count bookings |
| Wrong data types | Fixed dates, integers, ordered month category | Needed for correct sorting and analysis |
| Negative rate (1), rate of 5,400 (1), zero-guest bookings (166), "Undefined" segment (2 rows) | Removed (170 rows in total) | Impossible values or too few rows for reliable rates |

`reservation_status` was deliberately left out of the correlation analysis because it reveals the cancellation outcome directly (data leakage).

## Major Findings
1. **27.5%** of bookings are cancelled; the City Hotel (30.1%) cancels more than the Resort Hotel (23.5%).
2. **Online TA** is the largest channel (59.1% of bookings) and the riskiest (35.4% cancelled); Corporate is the lowest (12.1%).
3. Bookings made **180+ days ahead** are cancelled 39.7% of the time against 8.4% within 7 days (median lead time 80 vs 38 days for cancelled vs kept).
4. **"Non Refund"** deposits cancel 94.7% of the time (1,037 bookings), which is surprising and probably a data or customer-group quirk.
5. The Resort Hotel's average rate swings from about 49 (January) to about 188 (August); the City Hotel stays between about 85 and 128.
6. Repeat guests cancel 7.7% of the time against 28.3% for new guests.
7. No numeric feature correlates with cancellation above |0.19|, so predicting cancellation will need several features together.

The full list of 12 insights is in the notebook (Part 5).

## Project Structure
```
Hotel-Booking-Analysis/
├── dataset/hotel_bookings.csv
├── notebook/Task_01_Data_Analysis.ipynb
├── images/                  (visualization PNGs)
├── report/                  (Task_01_Report.pdf)
├── app/app.py               (Streamlit dashboard)
├── requirements.txt
└── README.md
```

## How to Run
```bash
git clone <your-repo-url>
cd Hotel-Booking-Analysis
pip install -r requirements.txt

# 1) Notebook (the CSV is already in dataset/)
jupyter notebook notebook/Task_01_Data_Analysis.ipynb      # Run All

# 2) Dashboard
streamlit run app/app.py
```
The notebook also runs in Google Colab: it downloads the dataset from Kaggle automatically if the CSV is not found.

## Sample Visualizations
![Correlation heatmap](images/visualization_07_heatmap_correlation.png)
![Lead time by cancellation](images/visualization_10_violin_leadtime_cancel.png)

## Author
Raza Ali
