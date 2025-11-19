import streamlit as st
import pandas as pd

def save_expenses(df):
    df.to_csv("expenses.csv", index=False)
    st.success(" Expenses saved to expenses.csv")

def load_expenses():
    uploaded = st.file_uploader("Upload expenses.csv", type="csv")
    if uploaded is not None:
        st.session_state.expenses = pd.read_csv(uploaded)
        st.success(" Expenses loaded successfully!")

def download_expenses(df):
    if not df.empty:
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button("Download Expenses", data=csv, file_name="expenses.csv", mime="text/csv")