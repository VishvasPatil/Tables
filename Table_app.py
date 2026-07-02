import streamlit as st
import pandas as pd

# -------------------------------------------------------
# Page Configuration
# -------------------------------------------------------
st.set_page_config(
    page_title="Multiplication Table Generator",
    page_icon="📚",
    layout="centered"
)

# -------------------------------------------------------
# Title
# -------------------------------------------------------
st.title("📚 Multiplication Table Generator")

st.write("Generate multiplication tables for numbers from **1 to 30**.")

# -------------------------------------------------------
# User Input
# -------------------------------------------------------
number = st.number_input(
    "Enter a number",
    min_value=1,
    max_value=30,
    value=1,
    step=1
)

limit = st.slider(
    "Table up to",
    min_value=10,
    max_value=50,
    value=10
)

# -------------------------------------------------------
# Generate Table
# -------------------------------------------------------
if st.button("Generate Table"):

    table = []

    for i in range(1, limit + 1):
        table.append([
            number,
            "×",
            i,
            "=",
            number * i
        ])

    df = pd.DataFrame(
        table,
        columns=["Number", "×", "Multiplier", "=", "Result"]
    )

    st.success(f"Multiplication Table of {number}")

    st.table(df)

# -------------------------------------------------------
# Footer
# -------------------------------------------------------
st.markdown("---")
st.write("Made with ❤️ using Streamlit")
