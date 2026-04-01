import streamlit as st
import pandas as pd

st.title("🚔 Crime Intelligence Assistant")
st.write("Upload CDR Dataset and ask investigation questions")

# Upload file
uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.write("Dataset Preview:")
    st.dataframe(df.head())

    st.subheader("💬 Ask a Question")
    query = st.text_input("Enter your query:")

    if query:
        query = query.lower()

        # Suspicious numbers (high frequency)
        if "suspicious" in query:
            freq = df['phone_number'].value_counts()
            suspicious = freq[freq > 3]
            st.write("🚨 Suspicious Numbers:")
            st.write(suspicious)

        # Frequent contacts
        elif "frequent" in query:
            freq = df['phone_number'].value_counts().head(5)
            st.write("📞 Top Frequent Contacts:")
            st.write(freq)

        # Night activity
        elif "night" in query:
            df['hour'] = pd.to_datetime(df['time']).dt.hour
            night_calls = df[(df['hour'] >= 22) | (df['hour'] <= 5)]
            st.write("🌙 Suspicious Night Activity:")
            st.dataframe(night_calls)

        else:
            st.write("❗ Query not recognized. Try:")
            st.write("- suspicious numbers")
            st.write("- frequent contacts")
            st.write("- night activity")