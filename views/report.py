import streamlit as st

def report_view():
    st.title("Medical Reports")

    st.subheader("Your Uploaded Reports")
    st.info("No reports uploaded yet.")

    st.subheader("Upload a New Report")
    uploaded_file = st.file_uploader("Choose a report file", type=["pdf", "jpg", "png"])

    if uploaded_file:
        st.success(f" '{uploaded_file.name}' uploaded successfully!")

        # Show file details
        st.write(f"**Filename:** {uploaded_file.name}")
        st.write(f"**File type:** {uploaded_file.type}")
        st.write(f"**Size:** {uploaded_file.size} bytes")

        # Display download button
        st.download_button(
            label=" Download Report",
            data=uploaded_file.getvalue(),
            file_name=uploaded_file.name,
            mime=uploaded_file.type
        )
