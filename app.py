import streamlit as st
import pandas as pd
import pickle

# Page setup
st.set_page_config(page_title="BigMart Predictor", page_icon="🛒")

# Header
st.title("🛒 BigMart Sales Predictor")
st.write("Enter product details and get smart sales prediction instantly")

# Sidebar (better UX)
st.sidebar.header("📌 Input Details")

mrp = st.sidebar.number_input("Item MRP", min_value=0.0, help="Enter product price")
visibility = st.sidebar.number_input("Item Visibility", min_value=0.0, help="Display visibility in store")

predict = st.sidebar.button("Predict")

# Main layout
st.markdown("---")

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📦 Input Summary")
    st.info(f"""
    **Item MRP:** {mrp}  
    **Visibility:** {visibility}
    """)

with col2:
    st.subheader("📊 Result")

    try:
        model = pickle.load(open("model.pkl", "rb"))

        if predict:
            data = pd.DataFrame([[mrp, visibility]],
                                columns=["Item_MRP", "Item_Visibility"])

            result = model.predict(data)[0]

            st.success(f"💰 Estimated Sales: {result:.2f}")
            st.balloons()

        else:
            st.warning("Click 'Predict' to see result")

    except:
        st.error("Model file missing!")

# Footer
st.markdown("---")
st.caption("Simple • Clean • Fast UI 🚀")