import streamlit as st
import polars as pl
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Data Analysis Dashboard",
    page_icon="📊",
    layout="wide"
)

# Title
st.title("📊 Data Analysis Dashboard")
st.markdown("---")

# Sidebar for file selection
with st.sidebar:
    st.header("📁 Data Source")
    
    # Get available CSV files from sample_data folder
    sample_data_path = Path("sample_data")
    csv_files = list(sample_data_path.glob("*.csv"))
    
    if not csv_files:
        st.error("❌ No CSV files found in the sample_data folder")
        st.stop()
    
    file_options = [f.name for f in csv_files]
    selected_file = st.selectbox("Select a data file:", file_options)

# Load data
try:
    df = pl.read_csv(
        f"sample_data/{selected_file}",
        encoding="utf-8",
        infer_schema_length=1000,
        quote_char='"',
        try_parse_dates=False
    )
except Exception as e:
    st.error(f"Error loading file: {e}")
    st.stop()

st.success(f"✅ Data loaded successfully! ({len(df)} rows, {len(df.columns)} columns)")
