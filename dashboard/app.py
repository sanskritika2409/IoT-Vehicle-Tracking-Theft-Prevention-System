import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Vehicle Tracking Dashboard", layout="wide")

st.title("🚗 IoT Vehicle Tracking Dashboard")

df = pd.read_csv("data/vehicle_history.csv")

st.write("CSV Columns Found:")
st.write(df.columns.tolist())

latest = df.iloc[-1]

lat_col = [c for c in df.columns if "lat" in c.lower()][0]
lon_col = [c for c in df.columns if "lon" in c.lower()][0]
speed_col = [c for c in df.columns if "speed" in c.lower()][0]

c1, c2, c3 = st.columns(3)

c1.metric("Latitude", latest[lat_col])
c2.metric("Longitude", latest[lon_col])
c3.metric("Speed", latest[speed_col])

st.subheader("Vehicle Route")

st.map(
    pd.DataFrame(
        {
            "lat": df[lat_col],
            "lon": df[lon_col]
        }
    )
)

fig = px.line(df, y=speed_col, title="Speed Trend")
st.plotly_chart(fig, use_container_width=True)

st.dataframe(df)