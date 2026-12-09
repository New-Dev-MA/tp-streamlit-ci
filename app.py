import streamlit as st
from utils import charger_donnees, calculer_total_ventes
st.title("Tableau de bord des ventes 2027")
df = charger_donnees()
total = calculer_total_ventes(df)
st.metric("Total des ventes", f"{total} €")
st.bar_chart(df.set_index("Mois")[["Ventes", "Objectif"]])
st.dataframe(df, use_container_width=True)