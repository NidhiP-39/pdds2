
import streamlit as st
import pandas as pd
from utils import summarize_data, plot_numeric_data, plot_categorical_data

st.title("Real-Time Dynamic Label Analyzer (Offline & Online)")

# --- Input Section ---
label = st.text_input("Enter Label (e.g., Sales, Student, Stock):")
uploaded_file = st.file_uploader("Upload CSV Data", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.subheader("Data Preview")
    st.dataframe(df.head())

    # --- Summary ---
    if st.button("Generate Summary & Insights"):
        st.subheader(f"Summary of {label} Data")
        summary = summarize_data(df)
        st.dataframe(summary)

        # --- Numeric Data Plots ---
        st.subheader("Numeric Data Visualization")
        fig1 = plot_numeric_data(df)
        st.pyplot(fig1)

        # --- Categorical Data Plots ---
        st.subheader("Categorical Data Visualization")
        fig2 = plot_categorical_data(df)
        st.pyplot(fig2)
