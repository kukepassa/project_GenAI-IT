# app.py
import streamlit as st
from core import generate_and_check_code

# Initialize session state for history
if "history" not in st.session_state:
    st.session_state.history = []

# Streamlit Interface
st.title("Automated Code Generator and Checker")

description = st.text_input("Enter code description:")

if st.button("Generate and Check"):
    if description:
        with st.spinner("Processing..."):
            result = generate_and_check_code(description)
            if "error" in result:
                st.error(result["error"])
            else:
                st.subheader("Generated Code")
                st.code(result["code"], language=result["language"])

                st.subheader("Generated Tests")
                st.code(result["tests"], language=result["language"])

                st.subheader("Lint Report")
                st.text(result["lint"])

                # Add to history
                st.session_state.history.append({
                    "description": description,
                    "code": result["code"],
                    "tests": result["tests"],
                    "lint": result["lint"],
                    "language": result["language"]
                })
    else:
        st.warning("Please enter a description.")

# Display history
if st.session_state.history:
    st.subheader("Request History")
    for idx, entry in enumerate(reversed(st.session_state.history), 1):
        with st.expander(f"Request #{len(st.session_state.history) - idx + 1}: {entry['description']}"):
            st.code(entry["code"], language=entry["language"])
            st.code(entry["tests"], language=entry["language"])
            st.text(entry["lint"])