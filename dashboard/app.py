import streamlit as pd_st
import pandas as pd
import sqlite3
import plotly.express as px
import os

# Set page configuration
pd_st.set_page_config(
    page_title="AeroSales Global Performance Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Styling for Premium Aesthetics
pd_st.markdown("""
    <style>
    .main {
        background-color: #f8f9fa;
    }
    .kpi-card {
        background-color: #ffffff;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        text-align: center;
        border-left: 5px solid #4361ee;
    }
    .kpi-title {
        font-size: 14px;
        color: #6c757d;
        font-weight: 600;
        margin-bottom: 5px;
    }
    .kpi-value {
        font-size: 28px;
        color: #212529;
        font-weight: 700;
    }
    h1, h2, h3 {
        color: #2b2d42;
    }
    </style>
""", unsafe_allow_html=True)

DB_PATH = '/Users/apple/.gemini/antigravity/scratch/sales_data_analyst_project/data/sales_database.db'

# Load Data from SQLite
@pd_st.cache_data
def load_data():
    conn = sqlite3.connect(DB_PATH)
    query = """
        SELECT 
            o.OrderID,
            o.OrderDate,
            o.CustomerID,
            c.CustomerName,
            c.Segment,
            c.Region,
            o.ProductID,
            p.ProductName,
            p.Category,
            p.SubCategory,
            o.Quantity,
            o.Discount,
            o.Sales,
            o.Profit
        FROM orders o
        JOIN customers c ON o.CustomerID = c.CustomerID
        JOIN products p ON o.ProductID = p.ProductID;
    """
    df = pd.read_sql_query(query, conn)
    df['OrderDate'] = pd.to_datetime(df['OrderDate'])
    conn.close()
    return df

# Main Dashboard App
def main():
    pd_st.title("📊 AeroSales Global Performance Dashboard")
    pd_st.markdown("### Executive Sales Analysis & Business Insights")
    pd_st.write("---")
    
    # Check if database exists
    if not os.path.exists(DB_PATH):
        pd_st.error("Database file not found! Please run the loaders first.")
        return

    df = load_data()

    # Sidebar Filter Section
    pd_st.sidebar.header("🔍 Filter Options")
    
    # 1. Date filter
    min_date = df['OrderDate'].min().to_pydatetime()
    max_date = df['OrderDate'].max().to_pydatetime()
    start_date, end_date = pd_st.sidebar.slider(
        "Select Order Date Range",
        min_value=min_date,
        max_value=max_date,
        value=(min_date, max_date),
        format="YYYY-MM-DD"
    )
    
    # 2. Region filter
    all_regions = sorted(df['Region'].unique())
    selected_regions = pd_st.sidebar.multiselect(
        "Select Region",
        options=all_regions,
        default=all_regions
    )
    
    # 3. Customer Segment Filter
    all_segments = sorted(df['Segment'].unique())
    selected_segments = pd_st.sidebar.multiselect(
        "Select Customer Segment",
        options=all_segments,
        default=all_segments
    )
    
    # 4. Product Category Filter
    all_categories = sorted(df['Category'].unique())
    selected_categories = pd_st.sidebar.multiselect(
        "Select Product Category",
        options=all_categories,
        default=all_categories
    )

    # Filter dataset
    filtered_df = df[
        (df['OrderDate'] >= pd.to_datetime(start_date)) &
        (df['OrderDate'] <= pd.to_datetime(end_date)) &
        (df['Region'].isin(selected_regions)) &
        (df['Segment'].isin(selected_segments)) &
        (df['Category'].isin(selected_categories))
    ]

    # KPI Metrics Calculation
    total_sales = filtered_df['Sales'].sum()
    total_profit = filtered_df['Profit'].sum()
    profit_margin = (total_profit / total_sales * 100) if total_sales > 0 else 0
    total_orders = filtered_df['OrderID'].nunique()
    avg_discount = filtered_df['Discount'].mean() * 100

    # Render KPI Cards in columns
    kpi_col1, kpi_col2, kpi_col3, kpi_col4, kpi_col5 = pd_st.columns(5)
    
    with kpi_col1:
        pd_st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-title">TOTAL SALES</div>
                <div class="kpi-value">${total_sales:,.2f}</div>
            </div>
        """, unsafe_allow_html=True)
        
    with kpi_col2:
        pd_st.markdown(f"""
            <div class="kpi-card" style="border-left-color: #4cc9f0;">
                <div class="kpi-title">NET PROFIT</div>
                <div class="kpi-value" style="color: {'#e63946' if total_profit < 0 else '#2a9d8f'};">${total_profit:,.2f}</div>
            </div>
        """, unsafe_allow_html=True)
        
    with kpi_col3:
        pd_st.markdown(f"""
            <div class="kpi-card" style="border-left-color: #f72585;">
                <div class="kpi-title">PROFIT MARGIN</div>
                <div class="kpi-value">{profit_margin:.2f}%</div>
            </div>
        """, unsafe_allow_html=True)
        
    with kpi_col4:
        pd_st.markdown(f"""
            <div class="kpi-card" style="border-left-color: #7209b7;">
                <div class="kpi-title">TOTAL ORDERS</div>
                <div class="kpi-value">{total_orders:,}</div>
            </div>
        """, unsafe_allow_html=True)
        
    with kpi_col5:
        pd_st.markdown(f"""
            <div class="kpi-card" style="border-left-color: #ffb703;">
                <div class="kpi-title">AVG DISCOUNT</div>
                <div class="kpi-value">{avg_discount:.1f}%</div>
            </div>
        """, unsafe_allow_html=True)

    pd_st.write("---")

    # Visualizations Section
    row1_col1, row1_col2 = pd_st.columns(2)
    
    with row1_col1:
        pd_st.subheader("📈 Monthly Sales & Profit Trend")
        df_trend = filtered_df.groupby(filtered_df['OrderDate'].dt.to_period('M')).agg({
            'Sales': 'sum',
            'Profit': 'sum'
        }).reset_index()
        df_trend['OrderDate'] = df_trend['OrderDate'].astype(str)
        
        fig_trend = px.line(
            df_trend, 
            x='OrderDate', 
            y=['Sales', 'Profit'], 
            labels={'value': 'Amount ($)', 'OrderDate': 'Month'},
            color_discrete_sequence=['#4361ee', '#4cc9f0'],
            markers=True
        )
        fig_trend.update_layout(legend_title_text='Metric', margin=dict(l=0, r=0, t=20, b=0))
        pd_st.plotly_chart(fig_trend, use_container_width=True)

    with row1_col2:
        pd_st.subheader("🗺️ Profit Margin by Region")
        df_reg = filtered_df.groupby('Region').agg({
            'Sales': 'sum',
            'Profit': 'sum'
        }).reset_index()
        df_reg['Margin %'] = (df_reg['Profit'] / df_reg['Sales'] * 100).round(2)
        df_reg = df_reg.sort_values(by='Margin %', ascending=True)
        
        fig_reg = px.bar(
            df_reg, 
            x='Margin %', 
            y='Region', 
            orientation='h',
            text='Margin %',
            color='Margin %',
            color_continuous_scale=px.colors.sequential.Teal
        )
        fig_reg.update_traces(texttemplate='%{text}%', textposition='outside')
        fig_reg.update_layout(margin=dict(l=0, r=0, t=20, b=0))
        pd_st.plotly_chart(fig_reg, use_container_width=True)

    pd_st.write("---")
    
    row2_col1, row2_col2 = pd_st.columns(2)
    
    with row2_col1:
        pd_st.subheader("📦 Category Comparison")
        df_cat = filtered_df.groupby('Category').agg({
            'Sales': 'sum',
            'Profit': 'sum'
        }).reset_index()
        df_cat_melted = pd.melt(df_cat, id_vars=['Category'], value_vars=['Sales', 'Profit'], var_name='Metric', value_name='Amount')
        
        fig_cat = px.bar(
            df_cat_melted,
            x='Category',
            y='Amount',
            color='Metric',
            barmode='group',
            color_discrete_sequence=['#3a0ca3', '#f72585']
        )
        fig_cat.update_layout(margin=dict(l=0, r=0, t=20, b=0))
        pd_st.plotly_chart(fig_cat, use_container_width=True)

    with row2_col2:
        pd_st.subheader("🛑 Discount Strategy Impact Analysis")
        df_disc = filtered_df.groupby(filtered_df['Discount'] * 100).agg({
            'OrderID': 'count',
            'Sales': 'sum',
            'Profit': 'sum'
        }).reset_index()
        df_disc['Margin %'] = (df_disc['Profit'] / df_disc['Sales'] * 100).round(2)
        df_disc.columns = ['Discount %', 'Order Count', 'Total Sales', 'Total Profit', 'Profit Margin %']
        
        fig_disc = px.bar(
            df_disc,
            x='Discount %',
            y='Total Profit',
            text='Profit Margin %',
            color='Profit Margin %',
            color_continuous_scale=px.colors.diverging.RdYlGn,
            labels={'Total Profit': 'Net Profit ($)'}
        )
        fig_disc.update_traces(texttemplate='%{text}%', textposition='outside')
        fig_disc.update_layout(margin=dict(l=0, r=0, t=20, b=0))
        pd_st.plotly_chart(fig_disc, use_container_width=True)

    # Clean Orders Data View
    pd_st.write("---")
    pd_st.subheader("📋 Order Transaction Details")
    pd_st.dataframe(filtered_df[['OrderID', 'OrderDate', 'CustomerName', 'Segment', 'Region', 'ProductName', 'Quantity', 'Discount', 'Sales', 'Profit']], use_container_width=True)

if __name__ == "__main__":
    main()
