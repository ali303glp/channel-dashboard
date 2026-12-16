import streamlit as st
import json
import numpy as np
import seaborn as sns 
import matplotlib.pyplot as plt
st.set_page_config(page_title="Channel Dashboard", page_icon="⚡")

st.title("⚡ Channel Dashboard")

with st.expander("Statistics"):
    uploaded_file = st.file_uploader("Choose a JSON file", type=["json"])

    if uploaded_file is not None:
        try:
            data = json.load(uploaded_file)

            messages = data.get("messages", [])

            st.write(f"Total messages: {len(messages)}")

            st.json(messages)

        except json.JSONDecodeError:
            st.error("Invalid JSON file!")

        except Exception as e:
            st.error(f"Error: {e}")
with st.expander('Statistics'):
    fig, ax = plt.subplots(1, 1, figsize=(10, 5))
    sns.histplot(np.random.randn(100), ax=ax)
    st.pyplot(fig)
