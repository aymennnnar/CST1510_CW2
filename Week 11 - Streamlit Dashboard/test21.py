import streamlit as st
import pandas as pd
my_df = pd.DataFrame({
    "item": ["Server 1", "Server 2", "Server 3"],
    "flagged": [True, False, False],
})

st.dataframe(my_df)

flagged = int(my_df["flagged"].sum())
st.metric("Flagged rows", flagged)

if flagged == 0:
    st.success("All good — 0 flagged")
elif flagged == 1:
    st.warning("1 flagged row")
else:
    st.error(f"{flagged} flagged rows")