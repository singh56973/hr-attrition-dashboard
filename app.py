import streamlit as st
import pandas as pd
import plotly.express as px
from utils import load_data, preprocess, attrition_rate

# Load Data
df = load_data()
df = preprocess(df)

# Title
st.title("📊 HR Attrition Dashboard")

# KPIs
col1, col2, col3 = st.columns(3)

col1.metric("Total Employees", len(df))
col2.metric("Attrition Rate (%)", attrition_rate(df))
col3.metric("Avg Monthly Income", int(df['MonthlyIncome'].mean()))

# Attrition by Department
fig1 = px.histogram(df, x="Department", color="Attrition",
                    title="Attrition by Department")
st.plotly_chart(fig1)

# Attrition by Age
fig2 = px.histogram(df, x="Age", color="Attrition",
                    title="Attrition by Age")
st.plotly_chart(fig2)

# Salary vs Attrition
fig3 = px.box(df, x="Attrition", y="MonthlyIncome",
              title="Salary vs Attrition")
st.plotly_chart(fig3)

# Job Role Analysis
fig4 = px.histogram(df, x="JobRole", color="Attrition",
                    title="Attrition by Job Role")
st.plotly_chart(fig4)

# Work-Life Balance
fig5 = px.histogram(df, x="WorkLifeBalance", color="Attrition",
                    title="Work-Life Balance Impact")
st.plotly_chart(fig5)

# Insights Section
st.subheader("📌 Key Insights")

st.markdown("""
- Employees with **low salary** show higher attrition  
- **Overtime workers** are more likely to leave  
- Attrition is highest in **Sales & R&D roles**  
- Poor **Work-Life Balance** strongly correlates with exits  
""")