from pathlib import Path

import pandas as pd
import streamlit as st

HERE = Path(__file__).parent
df = pd.read_csv(HERE / "data" / "taxis_clean.csv")

st.title("NYC Taxi Trip Dashboard")
options = sorted(df.pickup_borough.unique())
chosen = st.multiselect("Pickup borough", options, default=options)
view = df[df.pickup_borough.isin(chosen)]
if view.empty:
    st.info("Select at least one borough.")
    st.stop()

a, b, c = st.columns(3)
a.metric("Trips", f"{len(view):,}")
b.metric("Median fare", f"${view.fare.median():.2f}")
c.metric("Median miles", f"{view.distance.median():.2f}")

st.subheader("Trips by hour")
st.bar_chart(view.hour.value_counts().sort_index())
st.subheader("Distance (miles) vs fare ($)")
st.scatter_chart(view, x="distance", y="fare")
st.subheader("Average recorded tip (% of fare) by payment")
st.bar_chart(view.groupby("payment").tip_pct.mean())
st.subheader("Statistical summary")
st.dataframe(view[["distance", "fare", "tip", "total", "minutes"]].describe())
