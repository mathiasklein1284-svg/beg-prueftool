
import pandas as pd
import streamlit as st
from beg_pruefung_tool import beg_foerderpruefung

st.set_page_config(page_title="BEG-Prüftool", layout="wide")
st.title("🔍 BEG-Förderfähigkeitsprüfung für Rechnungspositionen")

st.markdown("""
Geben Sie einzelne Positionen ein oder laden Sie eine Excel-Datei hoch mit den Spalten **Positionstext** und **Gewerk**.
""")

tab1, tab2 = st.tabs(["📝 Einzelprüfung", "📁 Excel-Upload"])

with tab1:
    pos = st.text_area("Rechnungsposition", "z. B. Austausch Heizkörper mit Thermostatventil")
    gewerk = st.selectbox("Gewerk", ["HLS", "Elektro", "Fenster", "Dämmung"])
    if st.button("Prüfen"):
        ergebnis = beg_foerderpruefung(pos, gewerk)
        st.write(ergebnis)

with tab2:
    file = st.file_uploader("Excel-Datei hochladen", type=["xlsx"])
    if file:
        df = pd.read_excel(file)
        results = []
        for _, row in df.iterrows():
            res = beg_foerderpruefung(row["Positionstext"], row["Gewerk"])
            results.append(res)
        result_df = pd.DataFrame(results)
        st.dataframe(result_df)

        # Optional: Download
        csv = result_df.to_csv(index=False).encode("utf-8")
        st.download_button("📥 Ergebnisse als CSV herunterladen", data=csv, file_name="beg_pruefung_ergebnisse.csv")
