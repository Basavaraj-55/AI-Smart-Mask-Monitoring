import streamlit as st
import pandas as pd

st.title("📊 Analytics Dashboard")

data = {
    "Category": ["Mask", "No Mask"],
    "Count": [85, 15]
}

df = pd.DataFrame(data)

st.bar_chart(df.set_index("Category"))

st.success("Analytics Loaded Successfully")