import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Sales Insights Dashboard", layout="wide")

st.title("📊 E-commerce Sales Analytics Dashboard")

# Load Data
@st.cache_data
def load_data():
    return pd.read_csv('dataset/cleaned_sales_data.csv')

df = load_data()

# Sidebar Filters
st.sidebar.header("Filter Data")
category = st.sidebar.multiselect("Select Category", options=df['Product_Category'].unique(), default=df['Product_Category'].unique())
country = st.sidebar.multiselect("Select Country", options=df['Country'].unique(), default=df['Country'].unique())

filtered_df = df[(df['Product_Category'].isin(category)) & (df['Country'].isin(country))]

# KPIs
col1, col2, col3 = st.columns(3)
col1.metric("Total Revenue", f"${filtered_df['Total_Price'].sum():,.2f}")
col2.metric("Total Orders", len(filtered_df))
col3.metric("Avg Order Value", f"${filtered_df['Total_Price'].mean():,.2f}")

# Layout
c1, c2 = st.columns(2)

with c1:
    fig_bar = px.bar(filtered_df.groupby('Product_Category')['Total_Price'].sum().reset_index(), 
                     x='Product_Category', y='Total_Price', title="Revenue by Category")
    st.plotly_chart(fig_bar, use_container_width=True)

with c2:
    fig_sun = px.sunburst(filtered_df, path=['Country', 'Status'], values='Total_Price', title="Sales by Region & Status")
    st.plotly_chart(fig_sun, use_container_width=True)

st.write("### Raw Cleaned Data Preview")
st.dataframe(filtered_df.head(10))