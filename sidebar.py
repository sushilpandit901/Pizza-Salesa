import streamlit as st
import pandas as pd
from read_clean import read_csv_data



df = read_csv_data()

def sidebar():
    # Sidebar
    st.sidebar.header(
        'Filter Data'
    )

    # Filter data using Pizza Size
    sizes = df['pizza_size'].unique()
    filter_sizes = st.sidebar.multiselect(
        'Pizza Size',
        options=sizes,
        default=sizes
    )

    # Filter data using Pizza Category
    categories = df['pizza_category'].unique()
    filter_categories = st.sidebar.multiselect(
        'Pizza Category',
        options=categories,
        default=categories
    )
    
    filter_data = df[
        (df['pizza_category'].isin(filter_categories)) &
        (df["pizza_size"].isin(filter_sizes))
    ]

    if filter_data.empty:
        st.toast(':red[Filter Data Field Cannot be Empty.]')
        st.stop()
    
    return filter_data