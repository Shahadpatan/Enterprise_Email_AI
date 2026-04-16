import streamlit as st

st.title("Enterprise AI Email Classifier & Auto-Responder")

email = st.text_area("Enter Email Content:")

if email:
    st.write("Processing email...")

    # Classification
    if "refund" in email.lower():
        category = "Complaint"
    elif "price" in email.lower():
        category = "Inquiry"
    elif "technical issue" in email.lower():
        category = "Support"
    else:
        category = "General"

    st.subheader("Category:")
    st.success(category)

    # Auto Reply
    if category == "Complaint":
        reply = "We are sorry for the inconvenience. Our team will resolve your issue shortly."
    elif category == "Inquiry":
        reply = "Thank you for your inquiry. We will provide the requested details soon."
    elif category == "Support":
        reply = "Our support team is reviewing your issue and will contact you shortly."
    else:
        reply = "Thank you for contacting us. We will respond soon."

    st.subheader("Auto Reply:")
    st.info(reply)