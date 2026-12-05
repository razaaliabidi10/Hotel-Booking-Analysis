"""Hotel Booking Demand: Streamlit dashboard (Task 01 bonus).
Run from the project root:  streamlit run app/app.py
"""
import os
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Hotel Booking Dashboard", layout="wide")
MONTHS = ["January","February","March","April","May","June","July",
          "August","September","October","November","December"]

@st.cache_data
def load_data():
    path = os.path.join(os.path.dirname(__file__), "..", "dataset", "hotel_bookings.csv")
    df = pd.read_csv(path)
    # same cleaning steps as the notebook
    df = df.drop(columns=["company"], errors="ignore")
    df["agent"] = df["agent"].fillna(0)
    df["country"] = df["country"].fillna("Unknown")
    df["children"] = df["children"].fillna(df["children"].median())
    df = df.drop_duplicates()
    df = df.rename(columns={"adr": "avg_daily_rate", "is_canceled": "is_cancelled",
                            "arrival_date_month": "arrival_month", "arrival_date_year": "arrival_year",
                            "total_of_special_requests": "special_requests"})
    guests = df.adults + df.children + df.babies
    df = df[(df.avg_daily_rate >= 0) & (df.avg_daily_rate <= 1000) & (guests > 0)
            & (df.market_segment != "Undefined")].copy()
    df["total_nights"] = df.stays_in_weekend_nights + df.stays_in_week_nights
    df["arrival_month"] = pd.Categorical(df["arrival_month"], categories=MONTHS, ordered=True)
    df["cancel_label"] = df.is_cancelled.map({0: "Not Cancelled", 1: "Cancelled"})
    return df

df = load_data()

# ---- Sidebar filters
st.sidebar.header("Filters")
hotels = st.sidebar.multiselect("Hotel", sorted(df.hotel.unique()), default=sorted(df.hotel.unique()))
years = st.sidebar.multiselect("Arrival year", sorted(df.arrival_year.unique()), default=sorted(df.arrival_year.unique()))
segs = st.sidebar.multiselect("Market segment", sorted(df.market_segment.unique()), default=sorted(df.market_segment.unique()))
f = df[df.hotel.isin(hotels) & df.arrival_year.isin(years) & df.market_segment.isin(segs)]

st.title("🏨 Hotel Booking Demand Dashboard")
st.caption("Devixo Solutions | AI/ML Internship | Task 01 | Raza Ali")
if f.empty:
    st.warning("No data for the selected filters."); st.stop()

# ---- KPIs
c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Total bookings", f"{len(f):,}")
c2.metric("Columns", df.shape[1])
c3.metric("Cancellation rate", f"{f.is_cancelled.mean()*100:.1f}%")
c4.metric("Avg daily rate", f"{f.avg_daily_rate.mean():.0f}")
c5.metric("Median lead time", f"{f.lead_time.median():.0f} days")

tab1, tab2, tab3, tab4 = st.tabs(["Overview", "Cancellations", "Correlation", "Data & Stats"])

with tab1:
    a, b = st.columns(2)
    m = f.groupby(["arrival_month", "hotel"], observed=True).avg_daily_rate.mean().reset_index()
    a.plotly_chart(px.line(m, x="arrival_month", y="avg_daily_rate", color="hotel", markers=True,
                           title="Average daily rate by arrival month"), width="stretch")
    b.plotly_chart(px.pie(f, names="market_segment", title="Bookings by market segment"), width="stretch")
    st.plotly_chart(px.histogram(f, x="lead_time", nbins=50, title="Lead time distribution"), width="stretch")

with tab2:
    a, b = st.columns(2)
    seg = (f.groupby("market_segment").is_cancelled.mean() * 100).reset_index()
    a.plotly_chart(px.bar(seg, x="market_segment", y="is_cancelled", title="Cancellation rate (%) by market segment"),
                   width="stretch")
    b.plotly_chart(px.box(f, x="cancel_label", y="lead_time", title="Lead time: cancelled vs kept"),
                   width="stretch")
    st.plotly_chart(px.histogram(f, x="deposit_type", color="cancel_label", barmode="group",
                                 title="Deposit type vs cancellation"), width="stretch")

with tab3:
    cols = ["is_cancelled", "lead_time", "avg_daily_rate", "total_nights",
            "special_requests", "booking_changes", "previous_cancellations", "days_in_waiting_list"]
    st.plotly_chart(px.imshow(f[cols].corr().round(2), text_auto=True, color_continuous_scale="RdBu_r",
                              zmin=-1, zmax=1, title="Correlation heatmap"), width="stretch")

with tab4:
    st.subheader("Summary statistics")
    st.dataframe(f[["lead_time", "avg_daily_rate", "total_nights", "special_requests"]].describe().T.round(2))
    st.subheader("Sample records")
    st.dataframe(f.sample(min(100, len(f)), random_state=1))

st.subheader("Key insights (full-data results from the notebook)")
st.markdown("""
- **27.5%** of bookings are cancelled; the City Hotel (30.1%) cancels more than the Resort Hotel (23.5%).
- **Online TA** is the biggest channel (59.1% of bookings) and the riskiest (35.4% cancelled); Corporate is lowest (12.1%).
- Bookings made **180+ days ahead** are cancelled 39.7% of the time, against 8.4% within 7 days.
- The Resort Hotel's rate swings from about 49 (January) to about 188 (August); the City Hotel stays between about 85 and 128.
- Repeat guests cancel 7.7% of the time against 28.3% for new guests.
""")
