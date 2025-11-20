#medicine.py
import streamlit as st
def medicine_view():
    st.title(" Medicine Information")
    st.write("Browse medicines, add them to your cart, and place an order.")

    # Example medicine catalog
    medicines = [
        {"name": "Paracetamol", "use": "Fever, Pain relief"},
        {"name": "Amoxicillin", "use": "Bacterial infections"},
        {"name": "Cetirizine", "use": "Allergy relief"},
        {"name": "Ibuprofen", "use": "Pain, Inflammation"},
        {"name": "Azithromycin", "use": "Respiratory infections"},
        {"name": "Vitamin C", "use": "Immunity booster"},
        {"name": "Omeprazole", "use": "Acidity, GERD"},
        {"name": "Metformin", "use": "Diabetes management"},
        {"name": "Aspirin", "use": "Blood thinner"},
        {"name": "Loratadine", "use": "Allergy relief"},
    ]

    # Initialize cart in session state
    if "cart" not in st.session_state:
        st.session_state.cart = []

    st.subheader("Available Medicines")
    for med in medicines:
        col1, col2 = st.columns([3,1])
        with col1:
            st.write(f"**{med['name']}** - {med['use']}")
        with col2:
            if st.button(f"Add to Cart: {med['name']}"):
                st.session_state.cart.append(med)
                st.success(f"{med['name']} added to cart!")

    # Show cart
    st.subheader(" Your Cart")
    if st.session_state.cart:
        for item in st.session_state.cart:
            st.write(f"- {item['name']} ({item['use']})")
        if st.button("Place Order"):
            st.success(" Order placed successfully!")
            st.session_state.cart = []  # clear cart after order
    else:
        st.info("Your cart is empty. Add medicines to place an order.")
