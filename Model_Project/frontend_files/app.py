import streamlit as st
import requests

# Configure the page
st.set_page_config(page_title="SuperKart Forecaster", page_icon="🛒", layout="centered")

st.title("🛒 SuperKart Sales Forecaster")
st.markdown("Enter the product and store details below to predict the total sales revenue for the upcoming quarter.")
st.divider()

# --- Create Input Columns ---
col1, col2 = st.columns(2)

with col1:
    st.subheader("📦 Product Details")
    product_weight = st.number_input("Product Weight", min_value=0.0, value=12.6)
    product_mrp = st.number_input("Product MRP ($)", min_value=0.0, value=147.0)
    product_sugar = st.selectbox("Sugar Content", ["Low Sugar", "Regular", "No Sugar"])
    product_area = st.number_input("Allocated Display Area Ratio", min_value=0.0, max_value=1.0, value=0.06)
    product_type = st.selectbox("Product Type", [
        "Fruits and Vegetables", "Snack Foods", "Household", "Frozen Foods", 
        "Dairy", "Canned", "Baking Goods", "Health and Hygiene", "Soft Drinks", 
        "Meat", "Breads", "Hard Drinks", "Others", "Starchy Foods", "Breakfast", "Seafood"
    ])

with col2:
    st.subheader("🏪 Store Details")
    # REVERTED: Changed back to standard categories to prevent ML pipeline encoding errors
    store_type = st.selectbox("Store Type", ["Supermarket Type1", "Supermarket Type2", "Supermarket Type3", "Grocery Store"])
    store_size = st.selectbox("Store Size", ["Small", "Medium", "High"])
    city_type = st.selectbox("City Tier", ["Tier 1", "Tier 2", "Tier 3"])
    est_year = st.number_input("Establishment Year", min_value=1980, max_value=2026, value=2002)

st.divider()

# --- Prediction Execution ---
if st.button("Predict Sales Revenue", type="primary", use_container_width=True):
    # 1. Map UI inputs to exact feature names expected by the model
    payload = {
        "Product_Weight": product_weight,
        "Product_Sugar_Content": product_sugar,
        "Product_Allocated_Area": product_area,
        "Product_Type": product_type,
        "Product_MRP": product_mrp,
        "Store_Establishment_Year": est_year,
        "Store_Size": store_size,
        "Store_Location_City_Type": city_type,
        "Store_Type": store_type
    }
    
    # 2. Linked to production backend endpoint
    backend_url = "https://niral-ai-superkart-api-backend.hf.space/v1/predict"
    
    # 3. Send Request
    try:
        with st.spinner('Calculating forecast...'):
            response = requests.post(backend_url, json=payload, timeout=15)
            
        if response.status_code == 200:
            result = response.json()
            if 'predicted_sales' in result:
                st.success(f"### Estimated Revenue: **${result['predicted_sales']:,.2f}**")
            else:
                st.error(f"Backend Error: {result.get('error', 'Unknown error')}")
        else:
            st.error(f"Failed to connect to backend. Status Code: {response.status_code}")
            st.caption(f"Targeted endpoint: {backend_url}")
            
    except Exception as e:
        st.error("Error connecting to the backend API. Please verify that the Backend Space is running and the URL is correct.")
