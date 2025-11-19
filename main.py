import streamlit as st
import pandas as pd
from data_handler import save_expenses, load_expenses, download_expenses
from balances import add_expense, calculate_balances
from charts import show_charts

# Initialize session state
if 'expenses' not in st.session_state:
    st.session_state.expenses = pd.DataFrame(columns=['Date', 'PaidBy', 'Amount', 'Description', 'Members'])
if 'members' not in st.session_state:
    st.session_state.members = []

st.title(" SpendWise – Group Expense Tracker")

# Sidebar navigation
menu = st.sidebar.radio(
    " Navigate",
    ["Add Members", "Add Expense", "Expenses Table", "Dashboard & Balances", "Visualizations", "File Operations"]
)

# 1 Add Members
if menu == "Add Members":
    st.header("Add Members")

    new_member = st.text_input("Enter member name")

    if st.button("Add Member"):
        name = new_member.strip()

        if not name:
            st.error("Name cannot be empty.")
        elif not all(ch.isalpha() or ch.isspace() for ch in name):
            st.error("Name must contain only letters and spaces.")
        elif name in st.session_state.members:
            st.warning("Member already exists!")
        else:
            st.session_state.members.append(name)
            st.success(f"Added {name}!")

    st.write("### Current Members:")
    st.write(st.session_state.members)

# 2 Add Expense
elif menu == "Add Expense":
    st.header("Add Expense")
    if not st.session_state.members:
        st.warning("Please add members first!")
    else:
        date = st.date_input("Date")
        paid_by = st.selectbox("Who paid?", st.session_state.members)
        amount = st.number_input("Amount (Rs)", min_value=0, step=1, format="%d")

        description = st.text_input("Description")
        involved = st.multiselect("Shared among", st.session_state.members, default=st.session_state.members)

        if st.button("Add Expense"):
            add_expense(date, paid_by, amount, description, involved)
            st.success("Expense added successfully!")

# 3 Expenses Table
elif menu == "Expenses Table":
    st.header("All Expenses")
    st.write(st.session_state.expenses)

# 4 Dashboard & Balances
elif menu == "Dashboard & Balances":
    st.header("Dashboard Summary")
    if st.session_state.expenses.empty:
        st.warning("No expenses added yet!")
    else:
        df = st.session_state.expenses
        total = df['Amount'].sum()
        top_spender = df.groupby("PaidBy")['Amount'].sum().idxmax()
        avg = df['Amount'].mean()

        st.write(f"*Total Spent:* Rs{total}")
        st.write(f"*Top Spender:* {top_spender}")
        st.write(f"*Average per Expense:* Rs{avg:.2f}")

        st.subheader("Balances (Who owes whom)")
        balances = calculate_balances(df, st.session_state.members)
        for b in balances:
            st.write(b)

# 5 Visualizations
elif menu == "Visualizations":
    st.header("Expense Visualizations")
    if st.session_state.expenses.empty:
        st.warning("No data to visualize yet!")
    else:
        show_charts(st.session_state.expenses)

# 6 File Operations
elif menu == "File Operations":
    st.header("File Operations")
    if st.button("Save Expenses"):
        save_expenses(st.session_state.expenses)
    load_expenses()
    if not st.session_state.expenses.empty:
        download_expenses(st.session_state.expenses)