import streamlit as st

st.set_page_config(
    page_title="Teams",
    page_icon=":soccer:",
    layout="wide"
)

df_data = st.session_state["data"]

clubs = df_data["Club"].value_counts().index
club = st.sidebar.selectbox("Select a club", clubs)

df_filtered = df_data[df_data["Club"] == club].set_index("Name")

st.image(df_filtered.iloc[0]["Club Logo"])
st.markdown(f"## {club}")
columns = ["Age", "Overall", "Wage(£)", "Value(£)", "Joined", "Height(cm.)", "Weight(lbs.)", "Contract Valid Until", "Position", "Release Clause(£)"]
st.dataframe(df_filtered[columns], column_config={
    "Overall": st.column_config.ProgressColumn(
        "Overall", format="%d", min_value=0, max_value=100
    ),
    "Wage(£)": st.column_config.ProgressColumn("Weekly Wage", format="£%f", min_value=0, max_value=df_filtered["Wage(£)"].max()),
})
