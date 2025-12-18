import streamlit as st
import pandas as pd
import numpy as np
import time


st.set_page_config(page_title="Streamlit Demo App", page_icon="📊", layout="wide")

st.title("📊 Streamlit Demo App")
st.write(
    """
This simple app demonstrates **common Streamlit features**:

- **Text & layout** (titles, columns, markdown)
- **Widgets** (sliders, selectbox, checkbox, text input)
- **Charts** (line, bar, map)
- **DataFrames & tables**
- **Progress bars & status updates**
"""
)

st.sidebar.header("Controls")

# Sidebar controls
name = st.sidebar.text_input("Your name", "Streamlit User")
show_data = st.sidebar.checkbox("Show raw data", value=True)
chart_type = st.sidebar.selectbox("Chart type", ["Line chart", "Bar chart"])
num_points = st.sidebar.slider("Number of data points", 10, 200, 50, 10)

# Main content
st.subheader(f"Welcome, {name}! 👋")
st.write("Below is some **randomly generated demo data** you can explore.")

# Generate example data
np.random.seed(42)
data = pd.DataFrame(
    {
        "x": np.arange(num_points),
        "value_A": np.random.randn(num_points).cumsum(),
        "value_B": np.random.randn(num_points).cumsum(),
    }
)

if show_data:
    st.markdown("#### Raw Data")
    st.dataframe(data)

st.markdown("#### Interactive Chart")
if chart_type == "Line chart":
    st.line_chart(data.set_index("x"))
else:
    st.bar_chart(data.set_index("x"))

# Layout with columns
st.markdown("---")
st.subheader("Columns & Widgets Example")
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Metric A", value=f"{data['value_A'].iloc[-1]:.2f}")
with col2:
    st.metric("Metric B", value=f"{data['value_B'].iloc[-1]:.2f}")
with col3:
    if st.button("Re-run simulation"):
        st.experimental_rerun()

# Map example
st.markdown("---")
st.subheader("Map Example")

map_data = pd.DataFrame(
    np.random.randn(100, 2) / [50, 50] + [37.76, -122.4],
    columns=["lat", "lon"],
)
st.map(map_data)

# Progress bar & status
st.markdown("---")
st.subheader("Progress & Status Demo")

if st.button("Run long computation"):
    progress_bar = st.progress(0)
    status_text = st.empty()

    for i in range(100):
        progress_bar.progress(i + 1)
        status_text.text(f"Processing... {i + 1}%")
        time.sleep(0.02)

    status_text.text("✅ Done!")
    st.balloons()


