import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

def show_charts(df):
    # Bar Chart
    st.subheader(" Expenses by Payer")
    fig, ax = plt.subplots()
    sns.barplot(data=df, x="PaidBy", y="Amount", ax=ax)
    st.pyplot(fig)

    # Pie Chart
    st.subheader(" Category-wise Spending (Descriptions as categories)")
    fig, ax = plt.subplots()
    df.groupby("Description")['Amount'].sum().plot.pie(autopct="%1.1f%%", ax=ax)
    ax.set_ylabel("")
    st.pyplot(fig)

    # Monthly Trend
    st.subheader(" Monthly Trend")
    df['Date'] = pd.to_datetime(df['Date'])
    monthly = df.groupby(df['Date'].dt.to_period("M"))['Amount'].sum()
    fig, ax = plt.subplots()
    monthly.plot(ax=ax, marker="o")
    ax.set_xlabel("Month")
    ax.set_ylabel("Total Spent")
    st.pyplot(fig)
