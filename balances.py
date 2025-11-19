import streamlit as st
import pandas as pd

def add_expense(date, paid_by, amount, description, members):
    new_expense = pd.DataFrame([[date, paid_by, amount, description, ",".join(members)]],
                               columns=st.session_state.expenses.columns)
    st.session_state.expenses = pd.concat([st.session_state.expenses, new_expense], ignore_index=True)

def calculate_balances(df, members):
    balances = {m: 0 for m in members}

    for _, row in df.iterrows():
        amount = row['Amount']
        paid_by = row['PaidBy']
        involved = row['Members'].split(",")
        share = amount / len(involved)

        for person in involved:
            balances[person] -= share
        balances[paid_by] += amount

    results = []
    for m in members:
        if balances[m] < 0:
            results.append(f" {m} owes Rs{-balances[m]:.2f}")
        else:
            results.append(f" {m} should receive Rs{balances[m]:.2f}")
    return results
