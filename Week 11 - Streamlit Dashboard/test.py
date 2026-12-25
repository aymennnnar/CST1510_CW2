"""
YOUR FIRST APP
================
Not a script you run with `python` - a page you run with `streamlit run`.
Run:  streamlit run 01_your_first_app.py
"""

import streamlit as st

"""
CAR RECOMMENDATION APP
==============================
An example of a simple Streamlit app that recommends cars based on user input.

"""

import streamlit as st

# --- 1. Widgets return their current value ---------------------------

count = st.slider("Price Range", 0, 100000, 50000)
choice = st.selectbox("Type", ["SPORTS", "SEDAN"])

st.write(f"You picked: {choice}")
st.write(f"Price range is {count}")

if count >= 50000:
    st.write("You have selected a high-end vehicle type.")
    if choice == "SEDAN":
        st.write("Your best picks are mercedes s550, bmw 760li, audi a8.")
    elif choice == "SPORTS":
        st.write("Your best picks are ferrari f8, lamborghini revuelto, porsche 911.")
else:
    if choice == "SEDAN":
        st.write("Your best picks are toyota camry, honda accord, hyundai sonata.")
    elif choice == "SPORTS":
        st.write("Your best picks are ford mustang, chevrolet camaro, nissan 370z.")   
# --- 2. Moving a widget reruns the ENTIRE script from the top -----------
# Not just this line - every line above, again, from st.title() down.
# This keeps the mental model simple: no callbacks, no event handlers.

if st.button("Scan now"):
    st.write("Scanning...")


# --- 3. The catch: ordinary variables reset on every rerun -----------

if "count" not in st.session_state:
    st.session_state.count = 0

if st.button("Add one"):
    st.session_state.count += 1

st.write("Total clicks:", st.session_state.count)

# Without session_state, "Total clicks" would go back to 0 every single
# rerun - a plain variable does not survive the script running again.


# --- TRY IT ------------------------------------------------------------------
# 1. Add a checkbox and print whether it is checked.
# 2. Add your own st.session_state counter that decreases instead of increases.
# 3. Explain, in one sentence, why a plain Python variable cannot be used to
#    count clicks across reruns, but st.session_state can.
