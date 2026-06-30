import streamlit as st
import pandas as pd
import plotly.express as px
import uuid

st.set_page_config(page_title="Retail Operations Dashboard", layout="wide")

# Initialize session state for our inventory data
if 'inventory' not in st.session_state:
    st.session_state.inventory = pd.DataFrame(columns=[
        'Product_ID', 'Name', 'Category', 'Price_MAD', 'Stock_Level', 'Units_Sold', 'Total_Revenue_MAD'
    ])

SUPERMARKET_CATEGORIES = [
    "Bakery", "Beverages", "Canned Goods", "Dairy", "Dry Goods", 
    "Electronics", "Fresh Produce", "Frozen Foods", "Home Care", 
    "Meat & Seafood", "Personal Care", "Snacks"
]

# --- SIDEBAR NAVIGATION ---
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to:", ["Dashboard", "Inventory Manager"])

if page == "Inventory Manager":
    st.title("📦 Inventory Manager")
    st.markdown("Add new products to your supermarket inventory.")
    
    with st.form("add_product_form", clear_on_submit=True):
        st.subheader("Add New Product")
        
        col1, col2 = st.columns(2)
        with col1:
            name = st.text_input("Product Name")
            category = st.selectbox("Category", options=SUPERMARKET_CATEGORIES)
        with col2:
            price = st.number_input("Price (MAD)", min_value=0.0, format="%.2f")
            stock = st.number_input("Stock Level", min_value=0, step=1)
            sold = st.number_input("Units Sold", min_value=0, step=1)
            
        submitted = st.form_submit_button("Add Product")
        
        if submitted:
            if not name:
                st.error("Please enter a product name.")
            else:
                new_row = {
                    'Product_ID': str(uuid.uuid4())[:8].upper(),
                    'Name': name,
                    'Category': category,
                    'Price_MAD': price,
                    'Stock_Level': stock,
                    'Units_Sold': sold,
                    'Total_Revenue_MAD': round(price * sold, 2)
                }
                new_df = pd.DataFrame([new_row])
                # Append to existing inventory
                if st.session_state.inventory.empty:
                    st.session_state.inventory = new_df
                else:
                    st.session_state.inventory = pd.concat([st.session_state.inventory, new_df], ignore_index=True)
                st.success(f"Added '{name}' successfully!")

    st.markdown("---")
    st.subheader("Current Inventory Data")
    if st.session_state.inventory.empty:
        st.info("No products in inventory. Add some using the form above!")
    else:
        st.dataframe(st.session_state.inventory, width='stretch')
        # Allow clearing data
        if st.button("Clear All Data"):
            st.session_state.inventory = pd.DataFrame(columns=[
                'Product_ID', 'Name', 'Category', 'Price_MAD', 'Stock_Level', 'Units_Sold', 'Total_Revenue_MAD'
            ])
            st.rerun()

elif page == "Dashboard":
    st.title("📊 Retail Sales & Inventory Analytics")
    
    df = st.session_state.inventory
    
    if df.empty:
        st.info("No data available to display. Please go to the **Inventory Manager** tab to add products.")
    else:
        # --- SIDEBAR FILTERS ---
        st.sidebar.header("Data Filters")
        selected_categories = st.sidebar.multiselect(
            "Select Category:", 
            options=df['Category'].unique(), 
            default=df['Category'].unique()
        )
        
        if selected_categories:
            filtered_df = df[df['Category'].isin(selected_categories)]
        else:
            filtered_df = df.copy() # Fallback
            
        if filtered_df.empty:
            st.warning("No data matches the selected filters.")
        else:
            # --- TOP LEVEL KPIs ---
            total_revenue = filtered_df['Total_Revenue_MAD'].sum()
            low_stock_count = filtered_df[filtered_df['Stock_Level'] < 15].shape[0]

            col1, col2 = st.columns(2)
            with col1:
                st.metric(label="Total Department Revenue", value=f"{total_revenue:,.2f} MAD")
            with col2:
                st.metric(label="Critical Low Stock Alerts (<15 units)", value=low_stock_count, delta="-Needs Restock", delta_color="inverse")

            st.markdown("---")

            # --- CHARTS ---
            col3, col4 = st.columns(2)

            with col3:
                st.subheader("Revenue by Product Category")
                rev_data = filtered_df.groupby('Category')['Total_Revenue_MAD'].sum().reset_index()
                if not rev_data.empty and rev_data['Total_Revenue_MAD'].sum() > 0:
                    fig_rev = px.bar(rev_data, x='Category', y='Total_Revenue_MAD', color='Category')
                    st.plotly_chart(fig_rev, width='stretch')
                else:
                    st.write("No revenue data to chart yet.")

            with col4:
                st.subheader("Inventory Stock vs. Units Sold")
                if filtered_df['Stock_Level'].sum() > 0 or filtered_df['Units_Sold'].sum() > 0:
                    fig_scatter = px.scatter(filtered_df, x='Stock_Level', y='Units_Sold', color='Category',
                                             hover_data=['Name'], size='Price_MAD')
                    st.plotly_chart(fig_scatter, width='stretch')
                else:
                    st.write("No stock or sales data to chart yet.")

            # --- ACTIONABLE ITEMS ---
            st.subheader("⚠️ Urgent Action Required: Low Stock Items")
            
            urgent_df = filtered_df[filtered_df['Stock_Level'] < 15]
            
            if urgent_df.empty:
                st.success("All items are sufficiently stocked!")
            else:
                urgent_show = urgent_df[['Product_ID', 'Name', 'Category', 'Stock_Level', 'Price_MAD']].sort_values(by='Stock_Level')
                st.dataframe(urgent_show, width='stretch')

                # Add the download button
                st.download_button(
                    label="📥 Download Restock List (CSV)",
                    data=urgent_show.to_csv(index=False).encode('utf-8'),
                    file_name='urgent_restock.csv',
                    mime='text/csv',
                )
