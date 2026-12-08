import streamlit as st
import json

st.set_page_config(
    page_title="Wetter Freistadt",
    page_icon="🌤️",
    layout="wide"
)

st.title("Wetter Freistadt")
st.write("Willkommen bei deinem aktuellen Wetterberichtbericht aus Freistadt!")

with open("wetterdaten.json", "r", encoding="utf-8") as datei:
    wetterdaten = json.load(datei)

col1, col2 = st.columns(2)

with col1:
    st.metric("Temperatur", f"{wetterdaten['aussentemperatur']} °C")

with col2:
    st.metric("Windgeschwindigkeit", f"{wetterdaten['wind']} km/h")
